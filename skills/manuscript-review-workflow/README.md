# Manuscript Review Workflow Skill

A comprehensive skill package that orchestrates oncology manuscript review through a multi-stage diagnostic pipeline.

## What this skill does

This skill automatically routes manuscript review requests through:
1. **Manuscript triage** — identify claims, evidence, and decision-determinative issues
2. **Domain-specific audits** — deep dives into methods, figures, and immuno-oncology claims
3. **Pre-submission synthesis** — six-reviewer report with priority fixes

## Installation

1. Download the `manuscript-review-workflow.zip` file
2. In Claude.ai, go to **Settings → Skills** (or your account settings)
3. Click **Upload Skill** or **Add Custom Skill**
4. Select the `.zip` file
5. Confirm installation

The skill will now be available in your Claude account.

## Usage

Simply upload a manuscript and ask:

- "Pre-submission review for JCO"
- "Review this paper"
- "Audit this manuscript"
- "Check the design for bias"
- "Is this submission-ready?"

The workflow will automatically:
- Ask one clarifying question if needed
- Route to appropriate audit skills
- Synthesize results into a structured report

## Dependencies

This skill requires the following skills to be installed in your Claude account:
- manuscript-triage
- methods-statistics-audit
- figures-reporting-audit
- immuno-oncology-audit
- pre-submission-oncology-manuscript-review

If any of these are missing, the workflow will alert you.

## Support

For questions or issues, consult the SKILL.md file or the Claude.ai help documentation.
