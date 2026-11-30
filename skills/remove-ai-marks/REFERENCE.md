# Technical reference

## What this skill removes

### Text
High-confidence invisible/control characters, Unicode tag characters, and unusual spacing. Default mode intentionally preserves ZWJ/ZWNJ because they may be semantically meaningful.

### DOCX / PPTX / XLSX / ODT / EPUB
Known metadata fields are blanked while package members are preserved. Text-bearing XML/HTML is also passed through the Unicode cleaner.

### JPEG
The cleaner removes APP1 EXIF/XMP, APP11 JUMBF-style metadata (used by C2PA), APP13 IPTC and JPEG comments. APP2 ICC profiles are retained. JPEG entropy-coded image data is copied byte-for-byte, so pixels are not re-encoded.

### PNG
The cleaner removes `tEXt`, `zTXt`, `iTXt`, `eXIf` and `caBX` chunks. Critical image chunks and color-related chunks such as `iCCP`, `gAMA`, `cHRM` and `sRGB` are retained. IDAT pixel data is copied unchanged.

### PDF
Uses `pypdf` to clone the document and clear document metadata on a best-effort basis. Rewriting a PDF invalidates digital signatures and should not be represented as forensic sanitization.

## What this skill does not establish

A clean result does not establish human authorship. Absence of metadata is not evidence that a file was not generated or edited by AI. Robust statistical or pixel-domain watermarks may survive.
