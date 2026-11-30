#!/usr/bin/env python3
"""Build portable/MANUSCRIPT_REVIEW_KNOWLEDGE.md from the skills, for AI assistants other than Claude.

Run from the repository root: python3 scripts/build_portable.py
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
OUT = ROOT / "portable" / "MANUSCRIPT_REVIEW_KNOWLEDGE.md"

ORDER = [
    "manuscript-review-workflow",
    "pre-submission-oncology-manuscript-review",
    "manuscript-triage",
    "methods-statistics-audit",
    "immuno-oncology-audit",
    "figures-reporting-audit",
    "unrealized-claims-audit",
    "tracked-change-register",
    "collegial-professional-style",
    "straightforward-colleague-style",
]

HEADER = """# Manuscript review workflow: knowledge file

This file holds the complete instructions for the manuscript review workflow. It was written as a set of Claude skills; each skill is one module below. When the text says to run, use or call a skill (for example `manuscript-triage`), follow the module with that name in this file. When it mentions tools that the assistant does not have (connectors, skill installation, file rendering), use the closest equivalent available or skip the step and say so once.

Modules: {modules}

"""


def strip_frontmatter(text: str) -> tuple[str, str]:
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return "", text
    desc = ""
    d = re.search(r'^description:\s*"?(.*?)"?\s*$', m.group(1), re.M)
    if d:
        desc = d.group(1)
    return desc, text[m.end():]


def main() -> None:
    parts = [HEADER.format(modules=", ".join(ORDER))]
    for name in ORDER:
        folder = SKILLS / name
        desc, body = strip_frontmatter((folder / "SKILL.md").read_text(encoding="utf-8"))
        parts.append(f"\n\n---\n\n# MODULE: {name}\n\n")
        if desc:
            parts.append(f"When to use: {desc}\n\n")
        parts.append(body.strip() + "\n")
        for extra in sorted(p for p in folder.rglob("*.md") if p.name != "SKILL.md"):
            rel = extra.relative_to(folder)
            parts.append(f"\n\n## {name} / {rel}\n\n")
            parts.append(extra.read_text(encoding="utf-8").strip() + "\n")
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text("".join(parts), encoding="utf-8")
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
