---
name: remove-ai-marks
description: Inspect and clean user-owned text/files of invisible Unicode and removable provenance/metadata without claiming AI authorship detection or guaranteed watermark removal.
compatibility: Requires Python 3.10 or later and pypdf 5.0 or later.
---

# Remove AI Marks

Use this skill when the user asks to inspect or clean a file or pasted text for invisible Unicode, document/image metadata, C2PA-like embedded metadata, or similar provenance traces.

## Scope and claim discipline

This skill performs deterministic file hygiene. It does **not** prove that content is human-written and it does **not** contain an official Claude watermark detector.

Supported workflows:

- UTF-8 text and text-like files: `.txt`, `.md`, `.html`, `.htm`, `.svg`, `.csv`, `.json`, `.xml`, `.yaml`, `.yml`
- Office/package documents: `.docx`, `.pptx`, `.xlsx`, `.odt`, `.epub`
- PDF: metadata inspection and best-effort metadata removal with `pypdf`
- JPEG/JPG: lossless stripping of EXIF/XMP/IPTC/comment/JUMBF-style APP metadata while preserving ICC profiles
- PNG: lossless stripping of textual metadata, EXIF and `caBX` provenance chunks while preserving pixel data and ICC/color chunks

Not supported as a verified capability:

- secret or vendor-only statistical watermark detection
- guaranteed removal of token-sampling watermarks
- pixel-domain SynthID or other robust image watermarks
- C2PA soft binding that can re-associate content after local metadata is removed
- audio/video watermarks

If the user asks for statistical-text watermark removal, explain that no official Claude detector is bundled. You may offer a meaning-preserving rewrite as a separate stylistic transformation, but never claim the result is "undetectable" or verified watermark-free.

## Default workflow

1. Work only on content the user supplied or clearly owns/controls.
2. Inspect before cleaning.
3. Never overwrite the original unless the user explicitly asks for in-place modification.
4. Run:

```bash
python scripts/ai_mark_cleaner.py inspect INPUT --json
```

5. Summarize the findings briefly. Distinguish:
   - high-confidence invisible/control characters
   - ordinary metadata fields
   - provenance-like/C2PA-like metadata
   - unsupported/unknown marks
6. If cleaning is requested, write a sibling file with `.cleaned` before the extension:

```bash
python scripts/ai_mark_cleaner.py clean INPUT --output OUTPUT --json
```

7. Re-inspect the cleaned output:

```bash
python scripts/ai_mark_cleaner.py inspect OUTPUT --json
```

8. Give the user the cleaned file and state exactly what was removed. Do not overclaim.

## Text cleaning behavior

Default cleaning removes high-confidence hidden/control characters and normalizes unusual spacing while preserving ZWJ/ZWNJ because they can be meaningful in some languages and emoji.

Use `--aggressive` only when the user explicitly requests aggressive Unicode normalization. It additionally removes ZWJ/ZWNJ and applies NFKC normalization, which can change typography or language-specific behavior.

Examples:

```bash
python scripts/ai_mark_cleaner.py inspect draft.md --json
python scripts/ai_mark_cleaner.py clean draft.md --output draft.cleaned.md --json
python scripts/ai_mark_cleaner.py clean draft.txt --output draft.cleaned.txt --aggressive --json
```

## Package/document safety

For DOCX/PPTX/XLSX/ODT/EPUB, preserve the ZIP package structure and only rewrite text-bearing XML/HTML plus known metadata parts. Do not delete package members merely to remove metadata.

For PDFs, warn if the document is digitally signed: rewriting a PDF invalidates signatures. The cleaner preserves pages and common document structure on a best-effort basis but is not a forensic PDF sanitizer.

For JPEG/PNG, cleaning is lossless at the pixel level. ICC/color-profile data is retained by default because removing it can change visual rendering.

## Output language

Be concise. A useful completion report is:

- input type
- findings before
- actions taken
- findings after
- limitations relevant to that file type
- link to the cleaned file
