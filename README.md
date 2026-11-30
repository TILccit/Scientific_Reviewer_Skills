# Manuscript review (Claude plugin)

Pre-submission review of oncology and immunotherapy manuscripts. After installation, upload a manuscript and write "review this manuscript": one request runs three stages and delivers the files.

1. A referee-style pre-submission review (internal report plus a version for the authors).
2. An audit of what the manuscript could claim and does not.
3. A numbered register of proposed edits, applied as Word tracked changes for the IDs you approve.

Narrower requests ("pre-submission review only", "triage only", "check the statistics") run only the matching part. Name the target journal if you have one; otherwise the workflow defaults to European Journal of Cancer for clinical studies and JITC for translational ones.

## Install

The whole workflow is one plugin: `dist/manuscript-review.plugin`. When Claude sends this file in a chat, it appears with an install button; one click installs all eleven skills.

Fallback if plugins cannot be installed on your account: upload the eleven `dist/skills-*.zip` files one by one in the Skills settings. All eleven are needed.

Recommended: connect the PubMed and Clinical Trials connectors, which the review uses to verify references and registered trial designs. Without them it falls back to web search.

## Other AI assistants (ChatGPT, Gemini, Copilot)

The folder `portable/` has the same workflow as one instruction prompt and one knowledge file, with setup steps for each assistant. See `portable/README.md`.

## Contents

| Skill | Role |
|---|---|
| `manuscript-review-workflow` | Entry point; runs the three stages |
| `pre-submission-oncology-manuscript-review` | Stage 1, referee-style review |
| `manuscript-triage`, `methods-statistics-audit`, `immuno-oncology-audit`, `figures-reporting-audit` | Audits inside stage 1; also usable alone |
| `unrealized-claims-audit` | Stage 2 |
| `tracked-change-register` | Stage 3 |
| `collegial-professional-style`, `straightforward-colleague-style` | Tone of the cover note to the authors |
| `remove-ai-marks` | Removes hidden characters and file metadata from the delivered files |

No Project or account instructions are needed.

## Maintainer

After editing a skill in `skills/`, rebuild the plugin from the repository root:

```
zip -r dist/manuscript-review.plugin .claude-plugin skills -x "*.DS_Store"
python3 scripts/build_portable.py
```
