#!/usr/bin/env python3
"""Self-contained file hygiene for a Claude Web custom skill.

Deterministic operations only. No vendor detector and no claim of authorship.
"""
from __future__ import annotations

import argparse
import io
import json
import os
from pathlib import Path
import re
import shutil
import struct
import sys
import tempfile
import unicodedata
import zipfile
from collections import Counter
from typing import Any
from xml.etree import ElementTree as ET

VERSION = "1.0.0"

TEXT_EXTS = {".txt", ".md", ".html", ".htm", ".svg", ".csv", ".json", ".xml", ".yaml", ".yml"}
ZIP_EXTS = {".docx", ".pptx", ".xlsx", ".odt", ".epub"}
JPEG_EXTS = {".jpg", ".jpeg"}
PNG_EXTS = {".png"}
PDF_EXTS = {".pdf"}

# High-confidence invisible/control characters that are generally undesirable
# in ordinary user-facing prose. ZWJ/ZWNJ are deliberately excluded here.
REMOVE_DEFAULT = {
    0x00AD,  # SOFT HYPHEN
    0x180E,  # MONGOLIAN VOWEL SEPARATOR (deprecated)
    0x200B,  # ZERO WIDTH SPACE
    0x202A, 0x202B, 0x202C, 0x202D, 0x202E,  # bidi embeddings/overrides
    0x2060,  # WORD JOINER
    0x2066, 0x2067, 0x2068, 0x2069,  # bidi isolates
    0xFEFF,  # BOM / ZWNBSP when embedded
}
# Unicode tag characters can encode invisible payloads.
TAG_RANGE = range(0xE0000, 0xE0080)

# Convert unusual spaces to ASCII space. Preserve newlines/tabs.
SPACE_TO_ASCII = {
    0x00A0, 0x1680,
    *range(0x2000, 0x200B),
    0x202F, 0x205F, 0x3000,
}

AGGRESSIVE_EXTRA_REMOVE = {
    0x200C,  # ZWNJ
    0x200D,  # ZWJ
    0x034F,  # COMBINING GRAPHEME JOINER
    0x2061, 0x2062, 0x2063, 0x2064,  # invisible math operators
}

DOCX_METADATA_PARTS = {
    "docProps/core.xml",
    "docProps/app.xml",
    "docProps/custom.xml",
}
ODT_METADATA_PARTS = {"meta.xml"}
EPUB_METADATA_HINTS = {"content.opf", "metadata.opf"}

SENSITIVE_META_LOCALNAMES = {
    "creator", "lastModifiedBy", "keywords", "subject", "description",
    "category", "contentStatus", "version", "revision", "lastPrinted",
    "company", "manager", "template", "application", "appversion",
    "generator", "initial-creator", "printed-by", "editing-duration",
    "editing-cycles", "document-statistic",
}

PROVENANCE_KEYWORDS = (
    "c2pa", "content credential", "contentcredential", "provenance",
    "synthid", "ai-generated", "aigenerated", "generative-ai", "generator",
    "openai", "anthropic", "claude", "gemini", "firefly",
)


def localname(tag: str) -> str:
    return tag.split("}")[-1] if "}" in tag else tag


def decode_text(data: bytes) -> tuple[str, str]:
    try:
        if data.startswith(b"\xef\xbb\xbf"):
            return data.decode("utf-8-sig"), "utf-8-sig"
        return data.decode("utf-8"), "utf-8"
    except UnicodeDecodeError:
        # Deliberately refuse silent mojibake for unknown encodings.
        raise UnicodeError("File is not valid UTF-8 text; no changes made.")


def inspect_unicode(text: str) -> dict[str, Any]:
    findings: Counter[str] = Counter()
    positions = []
    for i, ch in enumerate(text):
        cp = ord(ch)
        reason = None
        if cp in REMOVE_DEFAULT:
            reason = "hidden/control"
        elif cp in TAG_RANGE:
            reason = "unicode-tag"
        elif cp in SPACE_TO_ASCII:
            reason = "nonstandard-space"
        elif cp in AGGRESSIVE_EXTRA_REMOVE:
            reason = "context-sensitive-invisible"
        elif unicodedata.category(ch) == "Cf":
            reason = "format-control"
        if reason:
            name = unicodedata.name(ch, "UNNAMED")
            key = f"U+{cp:04X} {name} [{reason}]"
            findings[key] += 1
            if len(positions) < 25:
                positions.append({"index": i, "codepoint": f"U+{cp:04X}", "name": name, "class": reason})
    return {
        "count": sum(findings.values()),
        "by_character": dict(findings),
        "sample_positions": positions,
    }


def clean_unicode(text: str, aggressive: bool = False) -> tuple[str, dict[str, Any]]:
    removed: Counter[str] = Counter()
    spaces_normalized = 0
    out = []
    remove_set = set(REMOVE_DEFAULT)
    if aggressive:
        remove_set |= AGGRESSIVE_EXTRA_REMOVE
    for ch in text:
        cp = ord(ch)
        if cp in remove_set or cp in TAG_RANGE:
            name = unicodedata.name(ch, "UNNAMED")
            removed[f"U+{cp:04X} {name}"] += 1
            continue
        if cp in SPACE_TO_ASCII:
            out.append(" ")
            spaces_normalized += 1
            continue
        out.append(ch)
    cleaned = "".join(out)
    normalization = "none"
    if aggressive:
        normalized = unicodedata.normalize("NFKC", cleaned)
        if normalized != cleaned:
            normalization = "NFKC"
        cleaned = normalized
    return cleaned, {
        "removed_count": sum(removed.values()),
        "removed": dict(removed),
        "spaces_normalized": spaces_normalized,
        "normalization": normalization,
    }


def looks_like_provenance(text: str) -> list[str]:
    low = text.lower()
    return sorted({kw for kw in PROVENANCE_KEYWORDS if kw in low})


def inspect_text_bytes(data: bytes) -> dict[str, Any]:
    text, enc = decode_text(data)
    return {
        "encoding": enc,
        "unicode": inspect_unicode(text),
        "provenance_keywords": looks_like_provenance(text),
    }


def clean_text_bytes(data: bytes, aggressive: bool = False) -> tuple[bytes, dict[str, Any]]:
    text, enc = decode_text(data)
    cleaned, report = clean_unicode(text, aggressive=aggressive)
    # Always write UTF-8 without BOM for deterministic hygiene.
    return cleaned.encode("utf-8"), {"input_encoding": enc, **report, "output_encoding": "utf-8"}


def clean_numeric_entities(text: str, aggressive: bool = False) -> tuple[str, dict[str, int]]:
    """Clean target Unicode codepoints represented as XML/HTML numeric entities."""
    removed = 0
    spaces = 0
    remove_set = set(REMOVE_DEFAULT) | set(TAG_RANGE)
    if aggressive:
        remove_set |= AGGRESSIVE_EXTRA_REMOVE

    pat = re.compile(r"&#(?:(?P<dec>[0-9]+)|x(?P<hex>[0-9A-Fa-f]+));", re.I)
    def repl(m: re.Match[str]) -> str:
        nonlocal removed, spaces
        cp = int(m.group("dec"), 10) if m.group("dec") else int(m.group("hex"), 16)
        if cp in remove_set:
            removed += 1
            return ""
        if cp in SPACE_TO_ASCII:
            spaces += 1
            return " "
        return m.group(0)
    return pat.sub(repl, text), {"entity_removed": removed, "entity_spaces_normalized": spaces}


def clean_markup_bytes(data: bytes, aggressive: bool = False) -> tuple[bytes, dict[str, Any]]:
    text, enc = decode_text(data)
    cleaned, report = clean_unicode(text, aggressive=aggressive)
    cleaned, ereport = clean_numeric_entities(cleaned, aggressive=aggressive)
    report["removed_count"] += ereport["entity_removed"]
    report["spaces_normalized"] += ereport["entity_spaces_normalized"]
    report.update(ereport)
    return cleaned.encode("utf-8"), {"input_encoding": enc, **report, "output_encoding": "utf-8"}


def sanitize_xml_metadata(xml_bytes: bytes) -> tuple[bytes, dict[str, Any]]:
    """Blank known metadata values while keeping XML/package structure intact."""
    try:
        root = ET.fromstring(xml_bytes)
    except ET.ParseError:
        # Fall back to Unicode cleaning only.
        try:
            return clean_text_bytes(xml_bytes)
        except Exception:
            return xml_bytes, {"metadata_fields_cleared": 0, "xml_parse_failed": True}

    cleared = []
    for elem in root.iter():
        lname = localname(elem.tag).lower()
        lname_hyphen = lname.replace("_", "-")
        if lname in SENSITIVE_META_LOCALNAMES or lname_hyphen in SENSITIVE_META_LOCALNAMES:
            if elem.text and elem.text.strip():
                cleared.append(lname)
            elem.text = None
        # Clear metadata-looking attribute values without deleting structure.
        for k in list(elem.attrib):
            kl = localname(k).lower()
            if kl in {"creator", "author", "producer", "generator", "company", "manager"}:
                if elem.attrib.get(k):
                    cleared.append("@" + kl)
                elem.attrib[k] = ""
    out = ET.tostring(root, encoding="utf-8", xml_declaration=xml_bytes.lstrip().startswith(b"<?xml"))
    return out, {"metadata_fields_cleared": len(cleared), "metadata_field_names": sorted(set(cleared))}


def zip_member_is_text(name: str, ext: str) -> bool:
    low = name.lower()
    if ext == ".docx":
        return low.startswith("word/") and low.endswith((".xml", ".rels"))
    if ext == ".pptx":
        return low.startswith("ppt/") and low.endswith((".xml", ".rels"))
    if ext == ".xlsx":
        return low.startswith("xl/") and low.endswith((".xml", ".rels"))
    if ext == ".odt":
        return low.endswith((".xml", ".rdf"))
    if ext == ".epub":
        return low.endswith((".xhtml", ".html", ".htm", ".xml", ".opf", ".ncx", ".css"))
    return False


def zip_member_is_metadata(name: str, ext: str) -> bool:
    low = name.lower()
    if ext in {".docx", ".pptx", ".xlsx"}:
        return name in DOCX_METADATA_PARTS
    if ext == ".odt":
        return name in ODT_METADATA_PARTS
    if ext == ".epub":
        return low.endswith(".opf") or any(h in low for h in EPUB_METADATA_HINTS)
    return False


def inspect_zip(path: Path) -> dict[str, Any]:
    ext = path.suffix.lower()
    result = {"members": 0, "text_unicode_count": 0, "metadata_parts": [], "provenance_hits": []}
    with zipfile.ZipFile(path, "r") as zf:
        result["members"] = len(zf.infolist())
        for zi in zf.infolist():
            name = zi.filename
            if zip_member_is_metadata(name, ext):
                result["metadata_parts"].append(name)
            if zip_member_is_text(name, ext) or zip_member_is_metadata(name, ext):
                if zi.file_size > 20_000_000:
                    continue
                data = zf.read(zi)
                try:
                    text, _ = decode_text(data)
                except Exception:
                    continue
                u = inspect_unicode(text)
                result["text_unicode_count"] += u["count"]
                hits = looks_like_provenance(text)
                if hits:
                    result["provenance_hits"].append({"member": name, "keywords": hits})
    return result


def clean_zip(path: Path, output: Path, aggressive: bool = False) -> dict[str, Any]:
    ext = path.suffix.lower()
    stats = {
        "members_rewritten": 0,
        "unicode_removed": 0,
        "spaces_normalized": 0,
        "metadata_fields_cleared": 0,
        "metadata_parts_processed": [],
    }
    with zipfile.ZipFile(path, "r") as zin, zipfile.ZipFile(output, "w") as zout:
        for zi in zin.infolist():
            data = zin.read(zi)
            new_data = data
            changed = False
            if zip_member_is_metadata(zi.filename, ext):
                new_data, mr = sanitize_xml_metadata(data)
                stats["metadata_fields_cleared"] += mr.get("metadata_fields_cleared", 0)
                stats["metadata_parts_processed"].append(zi.filename)
                # Also clean high-confidence Unicode from metadata XML.
                try:
                    new_data, tr = clean_markup_bytes(new_data, aggressive=aggressive)
                    stats["unicode_removed"] += tr["removed_count"]
                    stats["spaces_normalized"] += tr["spaces_normalized"]
                except Exception:
                    pass
                changed = new_data != data
            elif zip_member_is_text(zi.filename, ext):
                try:
                    new_data, tr = clean_markup_bytes(data, aggressive=aggressive)
                    stats["unicode_removed"] += tr["removed_count"]
                    stats["spaces_normalized"] += tr["spaces_normalized"]
                    changed = new_data != data
                except Exception:
                    pass
            if changed:
                stats["members_rewritten"] += 1
            # Preserve member metadata and compression method.
            new_zi = zipfile.ZipInfo(zi.filename, date_time=zi.date_time)
            new_zi.compress_type = zi.compress_type
            new_zi.comment = zi.comment
            new_zi.extra = zi.extra
            new_zi.internal_attr = zi.internal_attr
            new_zi.external_attr = zi.external_attr
            new_zi.create_system = zi.create_system
            new_zi.flag_bits = zi.flag_bits
            zout.writestr(new_zi, new_data)
    return stats


def iter_jpeg_segments(data: bytes):
    if not data.startswith(b"\xff\xd8"):
        raise ValueError("Not a JPEG file")
    yield (0xD8, data[:2], b"")
    i = 2
    n = len(data)
    while i < n:
        if data[i] != 0xFF:
            # Scan data should only occur after SOS; emit remainder.
            yield (None, data[i:], b"")
            return
        start = i
        while i < n and data[i] == 0xFF:
            i += 1
        if i >= n:
            return
        marker = data[i]
        i += 1
        if marker in (0xD9,):
            yield (marker, data[start:i], b"")
            return
        if marker in range(0xD0, 0xD8) or marker == 0x01:
            yield (marker, data[start:i], b"")
            continue
        if i + 2 > n:
            raise ValueError("Malformed JPEG segment")
        seglen = struct.unpack(">H", data[i:i+2])[0]
        end = i + seglen
        if end > n or seglen < 2:
            raise ValueError("Malformed JPEG segment length")
        raw = data[start:end]
        payload = data[i+2:end]
        yield (marker, raw, payload)
        i = end
        if marker == 0xDA:  # Start of Scan: rest is entropy-coded pixels until EOI.
            yield (None, data[i:], b"")
            return


def classify_jpeg_metadata(marker: int | None, payload: bytes) -> str | None:
    if marker is None:
        return None
    if marker == 0xE1:
        if payload.startswith(b"Exif\x00\x00"):
            return "EXIF"
        if b"http://ns.adobe.com/xap/1.0/" in payload[:128] or b"xmpmeta" in payload.lower():
            return "XMP"
        return "APP1"
    if marker == 0xEB:
        # APP11 is used by JPEG Universal Metadata Box Format (JUMBF), including C2PA.
        return "APP11/JUMBF"
    if marker == 0xED:
        return "APP13/IPTC"
    if marker == 0xFE:
        return "JPEG comment"
    return None


def inspect_jpeg(path: Path) -> dict[str, Any]:
    data = path.read_bytes()
    c = Counter()
    for marker, raw, payload in iter_jpeg_segments(data):
        kind = classify_jpeg_metadata(marker, payload)
        if kind:
            c[kind] += 1
    return {"metadata_segments": dict(c), "pixel_reencoding_required": False}


def clean_jpeg(path: Path, output: Path) -> dict[str, Any]:
    data = path.read_bytes()
    out = bytearray()
    removed = Counter()
    for marker, raw, payload in iter_jpeg_segments(data):
        if marker == 0xD8:
            out += raw
            continue
        if marker is None:
            out += raw
            continue
        kind = classify_jpeg_metadata(marker, payload)
        # Preserve APP2 ICC and all unclassified application segments.
        if kind:
            removed[kind] += 1
            continue
        out += raw
    output.write_bytes(bytes(out))
    return {"removed_segments": dict(removed), "pixel_reencoded": False, "icc_preserved": True}


def parse_png_chunks(data: bytes):
    sig = b"\x89PNG\r\n\x1a\n"
    if not data.startswith(sig):
        raise ValueError("Not a PNG file")
    yield (b"SIGN", sig, b"")
    i = len(sig)
    while i < len(data):
        if i + 12 > len(data):
            raise ValueError("Malformed PNG")
        length = struct.unpack(">I", data[i:i+4])[0]
        ctype = data[i+4:i+8]
        end = i + 12 + length
        if end > len(data):
            raise ValueError("Malformed PNG chunk")
        raw = data[i:end]
        payload = data[i+8:i+8+length]
        yield (ctype, raw, payload)
        i = end
        if ctype == b"IEND":
            break


def png_metadata_kind(ctype: bytes, payload: bytes) -> str | None:
    if ctype in {b"tEXt", b"zTXt", b"iTXt"}:
        return ctype.decode("ascii")
    if ctype == b"eXIf":
        return "EXIF"
    if ctype == b"caBX":
        return "C2PA/caBX"
    # Keep iCCP, cHRM, gAMA, sRGB, pHYs: they affect rendering/physical interpretation.
    return None


def inspect_png(path: Path) -> dict[str, Any]:
    c = Counter()
    for ctype, raw, payload in parse_png_chunks(path.read_bytes()):
        kind = png_metadata_kind(ctype, payload)
        if kind:
            c[kind] += 1
    return {"metadata_chunks": dict(c), "pixel_reencoding_required": False}


def clean_png(path: Path, output: Path) -> dict[str, Any]:
    removed = Counter()
    out = bytearray()
    for ctype, raw, payload in parse_png_chunks(path.read_bytes()):
        if ctype == b"SIGN":
            out += raw
            continue
        kind = png_metadata_kind(ctype, payload)
        if kind:
            removed[kind] += 1
            continue
        out += raw
    output.write_bytes(bytes(out))
    return {"removed_chunks": dict(removed), "pixel_reencoded": False, "color_profile_preserved": True}


def inspect_pdf(path: Path) -> dict[str, Any]:
    try:
        from pypdf import PdfReader
    except Exception as e:
        return {"available": False, "error": f"pypdf unavailable: {e}"}
    reader = PdfReader(str(path), strict=False)
    meta = dict(reader.metadata or {})
    text_meta = {str(k): str(v) for k, v in meta.items() if v is not None}
    provenance = []
    for k, v in text_meta.items():
        hits = looks_like_provenance(f"{k} {v}")
        if hits:
            provenance.append({"field": k, "keywords": hits})
    signed = False
    try:
        root = reader.trailer.get("/Root")
        if root and "/AcroForm" in root:
            form = root["/AcroForm"].get_object()
            fields = form.get("/Fields", [])
            for f in fields:
                obj = f.get_object()
                if obj.get("/FT") == "/Sig":
                    signed = True
                    break
    except Exception:
        pass
    return {
        "available": True,
        "pages": len(reader.pages),
        "metadata": text_meta,
        "provenance_hits": provenance,
        "digital_signature_fields_present": signed,
    }


def clean_pdf(path: Path, output: Path) -> dict[str, Any]:
    try:
        from pypdf import PdfReader, PdfWriter
    except Exception as e:
        raise RuntimeError(f"pypdf unavailable: {e}")
    reader = PdfReader(str(path), strict=False)
    before = dict(reader.metadata or {})
    writer = PdfWriter()
    # clone_document_from_reader preserves more structure than copying pages alone.
    writer.clone_document_from_reader(reader)
    try:
        writer.metadata = None
    except Exception:
        # Fall back to blank standard fields.
        writer.add_metadata({
            "/Title": "", "/Author": "", "/Subject": "", "/Creator": "",
            "/Producer": "", "/Keywords": "",
        })
    with open(output, "wb") as f:
        writer.write(f)
    after = inspect_pdf(output)
    return {
        "metadata_fields_before": len(before),
        "metadata_fields_after": len(after.get("metadata", {})) if after.get("available") else None,
        "digital_signatures_invalidated_if_present": True,
        "pages": len(reader.pages),
    }


def classify(path: Path) -> str:
    ext = path.suffix.lower()
    if ext in TEXT_EXTS:
        return "text"
    if ext in ZIP_EXTS:
        return ext[1:]
    if ext in JPEG_EXTS:
        return "jpeg"
    if ext in PNG_EXTS:
        return "png"
    if ext in PDF_EXTS:
        return "pdf"
    return "unknown"


def inspect_file(path: Path) -> dict[str, Any]:
    kind = classify(path)
    base = {"ok": True, "version": VERSION, "operation": "inspect", "path": str(path), "kind": kind}
    if kind == "text":
        base["report"] = inspect_text_bytes(path.read_bytes())
    elif kind in {"docx", "pptx", "xlsx", "odt", "epub"}:
        base["report"] = inspect_zip(path)
    elif kind == "jpeg":
        base["report"] = inspect_jpeg(path)
    elif kind == "png":
        base["report"] = inspect_png(path)
    elif kind == "pdf":
        base["report"] = inspect_pdf(path)
    else:
        base["ok"] = False
        base["error"] = "Unsupported file type; no changes made."
    return base


def default_output(path: Path) -> Path:
    return path.with_name(path.stem + ".cleaned" + path.suffix)


def clean_file(path: Path, output: Path, aggressive: bool = False) -> dict[str, Any]:
    kind = classify(path)
    if kind == "unknown":
        return {"ok": False, "version": VERSION, "operation": "clean", "kind": kind, "error": "Unsupported file type; no changes made."}
    if path.resolve() == output.resolve():
        return {"ok": False, "version": VERSION, "operation": "clean", "kind": kind, "error": "Refusing to overwrite input. Choose a separate output path."}
    output.parent.mkdir(parents=True, exist_ok=True)
    if kind == "text":
        data, report = clean_text_bytes(path.read_bytes(), aggressive=aggressive)
        output.write_bytes(data)
    elif kind in {"docx", "pptx", "xlsx", "odt", "epub"}:
        report = clean_zip(path, output, aggressive=aggressive)
    elif kind == "jpeg":
        report = clean_jpeg(path, output)
    elif kind == "png":
        report = clean_png(path, output)
    elif kind == "pdf":
        report = clean_pdf(path, output)
    else:
        raise AssertionError(kind)
    return {
        "ok": True,
        "version": VERSION,
        "operation": "clean",
        "kind": kind,
        "input": str(path),
        "output": str(output),
        "aggressive": aggressive,
        "report": report,
    }


def main() -> int:
    p = argparse.ArgumentParser(description="Inspect/clean invisible Unicode and removable file metadata.")
    p.add_argument("operation", choices=["inspect", "clean"])
    p.add_argument("input")
    p.add_argument("--output")
    p.add_argument("--aggressive", action="store_true")
    p.add_argument("--json", action="store_true")
    args = p.parse_args()

    path = Path(args.input)
    if not path.exists() or not path.is_file():
        result = {"ok": False, "error": f"Input file not found: {path}"}
    else:
        try:
            if args.operation == "inspect":
                result = inspect_file(path)
            else:
                output = Path(args.output) if args.output else default_output(path)
                result = clean_file(path, output, aggressive=args.aggressive)
        except Exception as e:
            result = {"ok": False, "version": VERSION, "operation": args.operation, "path": str(path), "error": f"{type(e).__name__}: {e}"}

    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print(result)
    return 0 if result.get("ok") else 2


if __name__ == "__main__":
    raise SystemExit(main())
