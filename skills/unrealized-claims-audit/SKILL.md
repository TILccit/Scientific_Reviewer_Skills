---
name: unrealized-claims-audit
description: "Use when the user asks what a manuscript is failing to claim, how to make a paper more interesting or higher-impact for a target journal, whether it is underclaiming, or asks for framing, positioning, repositioning, conceptual moves, missed opportunities, or 'other points to consider' after a review. Runs after, never instead of, pre-submission review."
---

# Unrealized Claims Audit

## Automatic invocation

Use this skill when the user asks any of the following about a manuscript, abstract, or figure set:

- what is this paper failing to claim
- is this underclaiming
- how do we make this more interesting for [journal]
- how do we raise the impact / ceiling of this paper
- framing, reframing, positioning, repositioning
- conceptual moves
- missed opportunities
- what else should I consider in how the text is written
- other points beyond the error list
- why will an editor find this boring
- what is the bigger story here

Trigger also when the user has just received a pre-submission review or an error list and asks whether there is anything else.

## Do not use this skill for

- referee-style critique of what reviewers will attack; use `pre-submission-oncology-manuscript-review`
- fixing errors, inconsistencies, statistics, or reporting; use the audit skills
- drafting or rewriting manuscript text; use `scientific-writer-clinical-oncology-cancer-immunotherapy`
- de-AI rewriting; use `humanizer`
- grant positioning; use `immuno-oncology-grant-review`

## Routing priority

This skill is the inverse of Reviewer 3 (claim discipline) in the pre-submission review skill. Reviewer 3 enforces claims downward. This skill checks whether claims are unnecessarily small.

Never run instead of pre-submission review. If a pre-submission review has already been run in the same thread, this audit builds on it and does not repeat or revisit its findings.

**Automatic trigger, scoped narrowly.** Run this skill automatically, without being separately asked, when the user uploads or pastes a **full manuscript** (not a single paragraph, sentence, or named section) and asks to revise, rewrite, or polish it. Full document, full revision request, is the trigger.

Do not auto-fire on:
- requests to revise, rewrite, or polish a single paragraph, section, or sentence
- requests to fix specific named issues only ("fix the Methods word count," "rewrite the abstract to 250 words")
- requests explicitly scoped to language, grammar, or wording only, with no invitation to reconsider content
- any pre-submission review request (that skill remains explicit-request-only and this one never substitutes for it)

When the automatic trigger fires:
1. Run the five checks first, silently, before drafting any revised text.
2. Present the audit as its own labeled section, ahead of the revised manuscript, not folded into it.
3. If fatal or major issues from a prior pre-submission review are outstanding and unresolved, state plainly that the audit's proposals are contingent on those being fixed, per the Hard Constraints, and do not draft the affected passages until the user confirms the fatal/major items are resolved or explicitly asks to proceed anyway.
4. Incorporate only Tier A findings into the revision by default. Tier B findings are reported with their kill condition and are not drafted into text; ask before building a section on an unrun analysis. Tier C findings are named and set aside.
5. If the user says "just revise the wording" or similar at any point, treat that as an explicit override: skip the automatic audit for that request and do a plain revision instead.

This automatic behavior is scoped to this skill's own firing condition. It does not change the gating on pre-submission review, which remains separate and explicit-request-only in all cases.

## Purpose

A pre-submission review answers one question: what will reviewers attack. This skill answers a different one: what is this paper failing to claim, and what would make an editor find it interesting rather than merely correct.

Most manuscripts that are technically sound but rejected as "descriptive," "incremental," or "of limited general interest" are not failing on data. They are failing because the authors did not state the largest claim their data already support, did not name the practice their data contradict, and did not run the one analysis on data they already hold that would have made the paper matter to a wider readership.

## Hard constraints

These override everything below. A skill that manufactures excitement is worse than no skill.

1. Every proposed claim must be traceable to a **named** figure panel, table, or dataset that already exists. Cite the panel.
2. Never invent a result, an effect size, a citation, or a predicted outcome.
3. Never propose a framing that depends on data not in hand. If new experiments are required, name that and stop.
4. For any proposal requiring a new analysis, state explicitly that the outcome is unknown, that it must be run before the framing is committed to, and **what result would kill the framing**.
5. If a prior review flagged fatal or major issues, state that this audit is contingent on their resolution. Never propose framing that rests on a contested number, a censored measurement, or a result under verification. When the decisive analysis is still pending, do not pick a framing: state the claim each plausible outcome would support, each with its kill condition, and say which outcome leaves the paper with the lower ceiling.
6. Do not soften, revisit, or relitigate errors identified at the review stage. Positioning is not a substitute for correctness.
7. Propose moves, not prose. Suggested wording is allowed only for a title, a single framing sentence, or a section heading.

## Evidence tiering

Label every proposal:

- **Tier A** — already supported by data in the manuscript, simply unstated. Zero risk. Highest priority.
- **Tier B** — supported only after an analysis runnable on data already in hand. Outcome unknown. Must carry a kill condition.
- **Tier C** — requires new experiments. Name it for completeness, do not build the paper's framing on it.

Order the output by tier. A Tier A finding always outranks a Tier B one.

## The five checks

Run all five. Consult `resources/audit_checks.md` for the detailed procedure of each.

### 1. Contradicted standard practice

Identify the metric, score, signature, assay convention, reporting habit, or textbook assumption that the manuscript's data undermine, and name it specifically. Search the literature to find what the field actually does, rather than relying on what the manuscript says the field does.

This is usually the single highest-value move available, because it converts a specialist finding into one relevant to everyone who uses the contradicted practice. A paper that says "we characterised X in our system" reaches the people who work on X. The same paper saying "the standard way of measuring X is wrong, and here is why" reaches everyone who measures X.

Required output: the named practice, its primary citation, the specific panel in this manuscript that contradicts it, and the size of the readership it reaches.

### 2. Unclaimed mechanism

Re-read every experiment for an interpretation the authors did not make. Pay particular attention to perturbation experiments, where the perturbation itself carries mechanistic meaning that authors frequently discard by reporting only the readout.

Ask of each experiment: what does this manipulation physically do, and what does the result therefore mean about mechanism, not just about magnitude?

This check is the main defence against the "descriptive, not mechanistic" rejection. In most such manuscripts the mechanism is already in the figures and is simply not stated.

### 3. Analyses available at zero experimental cost

List analyses computable from data already generated. Transcriptomic datasets are the richest source, since they contain every gene, not only the ones plotted.

For each, state what it would add, and tier it B with a kill condition.

### 4. Findings currently framed as caveats

Scan for results introduced apologetically: as limitations, as "complicating the interpretation," as confounders, as reasons a readout was unreliable. Ask of each whether it is in fact a finding.

Authors systematically under-report results that are inconvenient for their headline. These are often the most novel content in the paper.

### 5. Architecture and rhetoric

The layer between grammar and statistics, which neither a language review nor a methods audit covers. Check:

- Are the Results organised by assay, or by argument? Assay-order narration reads as a data dump; claim-order narration reads as a case.
- Is the central verb consistent across title, abstract, figure titles, Results headings, and Discussion? Inconsistency here is the strongest signal that a paper was assembled rather than authored.
- Are section headings parallel in grammar, tense, and length?
- Does the Introduction state a falsifiable prediction, or does it end on a vague gap statement? A stated prediction that the paper then falsifies is the cheapest available defence against "descriptive."
- Is there a summary figure or model schematic? If a graphical abstract is required anyway, it should carry the paper's conceptual claim, not restate the workflow.
- Do the keywords waste slots on abbreviations of terms already listed?
- Are the Results in active voice where a claim is being made?

## Output format

```markdown
## Unrealized Claims Audit
**Manuscript:** [title] | **Target journal:** [journal] | **Contingent on:** [outstanding fatal/major items by review ID (F1, M2), each mapped to the proposals it gates, or "none"]

### Highest-value move
[One move, with tier. What it changes about who reads the paper.]

### 1. Contradicted standard practice
[Named practice + citation | contradicting panel | reach | tier]

### 2. Unclaimed mechanism
[Experiment | what the perturbation actually does | unstated interpretation | tier]

### 3. Analyses available at zero experimental cost
[Analysis | data source already in hand | what it would add | tier | kill condition]

### 4. Findings currently framed as caveats
[Current framing | why it is a finding | proposed framing | tier]

### 5. Architecture and rhetoric
[Numbered list, most structural first]

### Journal fit consequence
[Whether the proposed moves change the venue calculus. One paragraph. Raise once, do not belabour.]

### What would kill each proposed framing
[For every Tier B proposal, the specific result that would invalidate it]
```

## Tone

Direct, evidence-based, no diplomatic softening. State the size of the opportunity plainly. Do not use promotional language about the manuscript. If the paper's ceiling is genuinely low and no move raises it, say so in one sentence rather than manufacturing options.

## Handoff

After this audit, wait. Do not draft the affected sections unless the user explicitly asks. Drafting is a separate gated stage handled by `scientific-writer-clinical-oncology-cancer-immunotherapy`.

If the user asks for a tracked-change register next, Tier A findings go to `tracked-change-register` as candidate IDs, each with its source panel or table and any review ID it is contingent on. Title and framing-sentence proposals that depend on a pending analysis are held, not registered.