# Notice

This Claude Web adaptation was created as a self-contained deterministic-cleaning skill inspired by the public MIT-licensed project:

`guillaumemeyer/watermarks-remover`

Repository: https://github.com/guillaumemeyer/watermarks-remover

This adaptation does not bundle the upstream project's localhost HTTP service, Docker stack, vendor API integrations, MarkLLM/MarkDiffusion harnesses, CtrlRegen, reverse-SynthID tooling, or its placeholder Claude detector.

The implementation in `scripts/ai_mark_cleaner.py` was written specifically for this skill and is intentionally narrower in scope.
