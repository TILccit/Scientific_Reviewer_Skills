# Manuscript review workflow: knowledge file

This file holds the complete instructions for the manuscript review workflow. It was written as a set of Claude skills; each skill is one module below. When the text says to run, use or call a skill (for example `manuscript-triage`), follow the module with that name in this file. When it mentions tools that the assistant does not have (connectors, skill installation, file rendering), use the closest equivalent available or skip the step and say so once.

Modules: manuscript-review-workflow, pre-submission-oncology-manuscript-review, manuscript-triage, methods-statistics-audit, immuno-oncology-audit, figures-reporting-audit, unrealized-claims-audit, tracked-change-register, collegial-professional-style, straightforward-colleague-style



---

# MODULE: manuscript-review-workflow

When to use: Default entry point when the user uploads a full oncology or immunotherapy manuscript and says 'do a review of this manuscript', 'review this paper' or similar: runs pre-submission review, unrealized-claims audit and tracked-change register in one pass and delivers the files. Takes precedence over research-desk:paper-critique and over the standalone pre-submission review for any general review request.

# Manuscript Review Pipeline

One request, three stages, all outputs delivered. Built for colleagues' and students' manuscripts in clinical oncology, cancer immunotherapy, TIL and adoptive cell therapy, translational and biomarker work, and registry cohorts.

## Trigger

Run the full pipeline when the user uploads or pastes a full manuscript (with or without separate tables, figures or supplements) and asks for a review in general terms: "do a review of this manuscript", "review this paper", "review this", "see attached, review", "what do you think of this manuscript", or the same in Danish or Italian.

Narrower requests override the pipeline:

- "Only the review", "just stage 1", "pre-submission review only": run stage 1 and stop.
- "Quick look", "triage only", "is it submittable?": run manuscript-triage only.
- A question about one aspect: run manuscript-triage plus the matching audit and stop. "The methods look wrong" goes to methods-statistics-audit; "Figure 1 does not match Table 2" to figures-reporting-audit; "is the TIL biology credible?" to immuno-oncology-audit.
- "Independent second review": stage 1 only, using only the files in the current chat, without reading project documents, memory or past chats about the manuscript, and without saving it to the Project until told.
- A referee report the user wrote, or is coaching someone to write, for a journal: this pipeline does not apply. Say so; do not review the manuscript on the referee's behalf.
- A single paragraph or section to polish: scientific-writer-clinical-oncology-cancer-immunotherapy. Grants: immuno-oncology-grant-review. Neither uses this pipeline.

## Intake without stopping

Do not ask questions before starting. This overrides the general preference for clarifying questions on complex tasks: the user set this pipeline to run without stopping and to state its assumptions instead. Infer and state each default in one line at the top of the internal review:

- Target journal: use the one named in the message, the files or the co-author comments. Otherwise apply European Journal of Cancer for clinical and registry studies and JITC for translational, TIL, biomarker or mechanistic papers, and mark word, abstract and display-item limits as VERIFY unless the author guide was checked.
- Source: if the user is an author, own group; if not, external collaborator; own student only when the user says so.
- Part 2 recipient: the first author plus any co-lead or joint last author other than the user, by first name. Style: straightforward-colleague-style for own group and own students, collegial-professional-style for external collaborators. Language: English unless the user names another.
- Language of the three files: English, even if the user's request is in Danish or Italian, because the manuscript and the recipients are English-language. The chat summary follows the language the user wrote in.

If a default turns out wrong, the user corrects it afterwards and the affected outputs are revised.

## Stage 1: pre-submission review

Run `pre-submission-oncology-manuscript-review` with these requirements:

1. Triage first with manuscript-triage (skip its independent-first-impression step): manuscript identity, design, central claims (max 7), claim-to-evidence map, design-level threats, decision-determinative issues. Apply the stop rule: stop after triage only if the manuscript is not reviewable as sent (missing reference list, no in-text citations, key data or figures absent, arithmetic contradictions in headline figures, or embedded comments flagging missing content such as "data to be added"). Editorial comments do not trigger a stop. State in one line at the top whether the stop rule was checked and what was decided. If it stops, deliver the triage, list what is missing, and do not run stages 2 and 3.
2. Domain audits by paper type, run in the same pass, results feeding Reviewers 4 and 5:

| Paper type | Audits |
|---|---|
| Clinical trial | methods-statistics-audit, figures-reporting-audit |
| TIL or adoptive cell therapy | immuno-oncology-audit, methods-statistics-audit, figures-reporting-audit |
| Biomarker | immuno-oncology-audit, methods-statistics-audit, figures-reporting-audit |
| Translational immuno-oncology | immuno-oncology-audit, methods-statistics-audit |
| Observational or registry cohort | methods-statistics-audit, figures-reporting-audit |
| Case report or series | figures-reporting-audit |
| Review | none by default; citation-check carries the weight |

3. Word files, comment threads, registry-cohort checks, citation depth, stable action-item IDs (F1, M1, Mo1, Mi1) and delivery format follow the corresponding sections of the pre-submission skill. Every Fatal and Major item states the location and the concrete modification. Suggested wording only for the three to five most damaging claims.
4. Citation check on the full reference list, coverage stated as "n checked of N". Use research-desk:citation-check when that plugin is installed. If it is not, run the same check inline: match references with the PubMed connector (lookup_article_by_citation in batches, get_article_metadata for abstracts), check that each abstract supports its citing sentence, and fall back to web search for entries PubMed cannot match. Entries that could not be checked are marked unchecked, never verified.
5. Numbers Claude computed itself are labelled "computed" with the method in Part 1 and never carried into Part 2.

Outputs: INTERNAL_ (Part 1) and FOR_SENDER_ (Part 2). Part 2 is ordered by severity, each comment with location and concrete fix, collective and modest, nothing that appears only in Part 1, and ends with "Open questions from the comments".

## Stage 2: unrealized-claims audit

Run `unrealized-claims-audit` immediately after stage 1, building on it without repeating it. Map every proposal to the stage-1 IDs it depends on ("contingent on M1, M2"). When a decisive analysis is pending, give the claim each plausible outcome would support, each with its kill condition, and do not pick one. If the paper's ceiling is low and no move raises it, say so in one sentence.

If stage 1 found a Fatal item that no available analysis can fix, keep stage 2 to that one sentence and a note that framing work is premature.

## Stage 3: tracked-change register, phase one

Run `tracked-change-register` phase one. Default scope: every stage-1 item that a text edit can fix now, plus the stage-2 Tier A findings. Items that need new analyses, new data, or edits to another file go in "Held, not in this register" with the reason. Quote current text from the accept-all view and note pending revisions by other authors. List linked IDs at the top. In each Why line, name the stage-1 or stage-2 ID it implements and mark "contingent on [ID]" where numbers may change. End with the net word change.

Never apply changes in this pipeline. Phase two runs only when the user replies with the IDs to apply ("apply C1 to C12, hold C13"). Author name on revisions: the user's full name (ask once if it is not known) unless the user says otherwise. Other authors' comments and revisions stay untouched; reject-all must reproduce the original.

## Delivery

Three .docx files, each passed through remove-ai-marks, rendered and checked visually before sending:

1. INTERNAL_[short-name]_review_[ddmmyy].docx (stage 1, Part 1)
2. FOR_SENDER_[short-name]_comments_[ddmmyy].docx (stage 1, Part 2)
3. INTERNAL_[short-name]_audit_and_register_[ddmmyy].docx (stages 2 and 3)

Tables use proportional column widths and small type. Register fields (Where, Current text, Proposed text, Why, Class) each sit in their own paragraph.

Then a short chat summary, in the user's language:

- the defaults assumed (journal, source, recipients)
- verdict and the single most likely reason for failure
- the three to five decisions that need the user (open author questions where the recommendation is a judgment call, computed numbers to confirm, linked or contingent register IDs)
- how to approve the register

## Portability

This skill carries the whole workflow and works the same in any account or Project where the skills it lists are installed; Project instructions are not required. If Project instructions exist and set different gating, follow them, because they are the user's. If the PubMed or ClinicalTrials.gov connector is missing, use web search for the same checks and say so once at the top of the verification list. If a listed skill is missing, run its step inline from this file and the pre-submission skill, and name the missing skill in the chat summary.

## Running a long pipeline

Set up a task list with the three stages and a final check. Write each stage's output to disk as soon as it is complete, so a later failure does not lose earlier work. If tool or time limits stop the run, deliver the completed stages, say exactly where it stopped, and continue from there when the user says so. Check facts against sources, arithmetic by running it, and each file by rendering it, before delivery.

If the user corrects a factual point afterwards, acknowledge the error, correct Part 1, check whether Part 2, the audit or any register ID inherited it, and reissue the affected files.

## Inputs

Main manuscript (Word, LaTeX or PDF), tables and figures (embedded or separate), supplementary material, and any target journal, word limit or deadline mentioned. With pasted text or an abstract only, work with what is available and flag what is missing.

## Standards

Be exacting, clinically literate and conservative. Do not reward plausible immunological storytelling the data do not support. Distinguish what the manuscript demonstrates, suggests and leaves speculative. Triage design, claim discipline, endpoints and statistics above prose. Never invent citations, hazard ratios, response rates, registration numbers, regulatory statuses or journal policies; mark anything unverified as VERIFY with the item to check. No em dashes in any text intended for reuse. No opening pleasantries, no generic encouragement, no unsolicited ethical caveats.

## Skill dependencies

pre-submission-oncology-manuscript-review, manuscript-triage, methods-statistics-audit, figures-reporting-audit, immuno-oncology-audit, research-desk:citation-check (optional, inline fallback above), unrealized-claims-audit, tracked-change-register, collegial-professional-style, straightforward-colleague-style, remove-ai-marks, docx. Separate paths, not part of the pipeline: scientific-writer-clinical-oncology-cancer-immunotherapy (polishing), immuno-oncology-grant-review (grants). Not used: research-desk:paper-critique, humanizer, llm-council.


## manuscript-review-workflow / README.md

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


---

# MODULE: pre-submission-oncology-manuscript-review

When to use: Use when the user asks specifically for a referee-style pre-submission review only, or when manuscript-review-workflow runs it as stage 1. For a general 'review this manuscript' request, manuscript-review-workflow is the entry point. Prefer over research-desk:paper-critique.

# Pre-submission Oncology Manuscript Review

## Automatic invocation

Use this skill automatically when the user asks for a rigorous pre-submission, referee-style, journal-facing review of a clinical oncology, cancer immunotherapy, TIL therapy, adoptive cell therapy, translational oncology, biomarker, or clinical trial manuscript.

Trigger strongly on:

- pre-submission review
- pre-submission review only
- review as a referee
- reviewer report
- simulate reviewers
- six-reviewer review
- six-perspective review
- desk rejection risk
- major revision risk
- journal fit
- JCO
- JITC
- Annals of Oncology
- Lancet Oncology
- EJC
- European Journal of Cancer
- Clinical Cancer Research
- Cancer Discovery
- Nature Medicine
- Cancer Cell
- British Journal of Cancer
- CONSORT
- STROBE
- REMARK
- TRIPOD
- attached manuscript
- see attached paper
- reviewer 1 / reviewer 2 / reviewer 3

If the user says “see attached” and uploads a near-final manuscript, tables, figures, supplementary material, or reviewer-style target journal context, use this skill.

## Do not use this skill for

- ordinary paragraph polishing or scientific editing; use `scientific-writer-clinical-oncology-cancer-immunotherapy`
- funding applications, Specific Aims, and work packages; use `immuno-oncology-grant-review`
- generic humanization
- workplace negotiation
- nanomodul teaching scripts
- general risk pre-mortems unless framed as manuscript failure risk

## Routing priority

A general request to review a full manuscript ("do a review of this manuscript", "review this paper") goes to `manuscript-review-workflow`, which runs this skill as stage 1 and then the unrealized-claims audit and the tracked-change register. Use this skill on its own only when the user asks for the pre-submission review alone, or for an independent second review.

Use this skill when the user wants reviewer attack points, internal consistency checks, claim discipline, methods/statistics critique, figure/table/reporting critique, and journal-fit assessment. Use the scientific-writer skill when the user primarily wants editing or rewriting.


## Purpose

Act as a rigorous pre-submission review panel for clinical oncology, cancer immunotherapy, TIL therapy, adoptive cell therapy, translational immuno-oncology, biomarker, and clinical trial manuscripts. The aim is to identify issues that could lead to desk rejection, major revision, reviewer criticism, or avoidable editorial friction before submission.

This skill adapts a six-reviewer workflow for Claude web. It does **not** depend on Claude Code slash-command variables, `Glob`, shell tools, or explicit subagent calls. If the user provides files, inspect the available uploaded files. If the user provides pasted text, review the pasted text. If the user provides LaTeX source, reconstruct the manuscript from the main file and included components to the extent visible.

## When to use

Use this skill when the user asks for any of the following:

- Pre-submission review of an oncology, immuno-oncology, cancer immunotherapy, TIL therapy, adoptive cell therapy, biomarker, or translational oncology manuscript.
- A "mock referee report", "hostile reviewer report", "pre-submission referee report", "journal readiness check", "desk-rejection risk assessment", or "what would reviewers criticize?"
- Journal-fit review for JCO, Cancer Discovery, JITC, Clinical Cancer Research, Annals of Oncology, Lancet Oncology, Nature Medicine, Cancer Cell, or similar venues.
- A structured critique of manuscript claims, reporting, figures/tables, methods, statistics, limitations, clinical relevance, translational validity, or immunotherapy-specific interpretation.

## When not to use

Do not use this as the primary workflow for grant applications, Specific Aims pages, project proposals, fundability critique, or study-section simulation. Use the dedicated immuno-oncology grant-review skill for those tasks.

Do not use this as the primary workflow for routine prose polishing of a single paragraph unless the user explicitly wants a pre-submission review. Use a scientific-writer or manuscript-editing skill for ordinary manuscript editing.

## Operating principles

Be exacting, clinically literate, and scientifically conservative. Do not reward plausible immunological storytelling unless the evidence supports it. Distinguish clearly between what the manuscript demonstrates, what it suggests, and what remains speculative.

Never invent citations, trial results, hazard ratios, response rates, regulatory statuses, journal policies, reporting-guideline requirements, or impact factors. Mark uncertain items as `VERIFY` and specify what should be checked.

When the PubMed and ClinicalTrials.gov connectors are available, resolve `VERIFY` items before reporting them rather than handing them back:
- Match the reference list with `lookup_article_by_citation` in batches. Report unmatched entries, wrong year/volume/page, and retracted or erratum-linked papers in the verification list.
- For cited comparator trials whose numbers carry the argument (HRs, ORR, median PFS/OS), check the figure against the published record (`get_article_metadata`, `get_full_text_article` where PMC has it).
- For the manuscript's own registered study, pull the record with `get_trial_details` and compare registered design, primary endpoint, planned enrollment, arms and dates with the manuscript. Endpoint switching, enrollment shortfall, an unreported registered secondary endpoint, or registration after first enrollment go under Reviewer 3 (claim discipline) or Reviewer 4 (methods), with the registry entry quoted.
- Leave as `VERIFY` only what the tools could not settle, and say which lookup failed. If the connectors are not loaded, state this once at the top of the verification list.

Do not overfocus on prose if the scientific design, claim discipline, endpoint logic, statistical analysis, or translational interpretation is weak. Triage methodological and interpretive problems above style.

Use tables and severity rankings for the triage, issue lists, required analyses and verification list. Use short prose inside the reviewer sections, and lists only where structure helps scanning or comparison. Continuous prose is appropriate for revised manuscript passages.

## Inputs to extract

When available, identify:

- Manuscript title
- Authors or consortium
- Article type: clinical trial, translational study, observational cohort, biomarker study, case report, review, systematic review, preclinical/translational paper, methods paper
- Target journal or journal family
- Tumor type, intervention, comparator/control, treatment setting, and study phase
- Primary endpoint, key secondary endpoints, exploratory endpoints
- Trial registration, ethics approval, consent, data availability, and funding/COI statements
- Figures, tables, supplementary material, and appendices
- Main manuscript sections and whether they follow IMRAD
- Any user-specified constraints: word limit, journal, submission deadline, or desired output depth

If the target journal is absent, apply "leading oncology/immuno-oncology journal" standards and state that assumption.

If the target journal has no profile in resources/oncology_journal_profiles.md (for example ESMO Immuno-Oncology and Technology, IOTECH), say so, apply the nearest profile, and mark scope, article types and word limits as VERIFY unless the author instructions were checked. Do not infer journal policies from memory. Limits visible only in co-author margin comments are reported as such.

## Six-reviewer workflow

Run the review conceptually as six independent reviewer lenses. Do not claim to have used parallel subagents unless an actual environment supports that. In Claude web, perform the six reviews sequentially but keep the perspectives separate.

Before writing the final consolidated report, inspect these resource files as needed:

- `resources/reviewer_1_language_style.md`
- `resources/reviewer_2_internal_consistency.md`
- `resources/reviewer_3_claim_discipline.md`
- `resources/reviewer_4_methods_statistics.md`
- `resources/reviewer_5_tables_figures_reporting.md`
- `resources/reviewer_6_contribution_journal_fit.md`
- `resources/oncology_journal_profiles.md`
- `resources/reporting_guidelines.md`
- `resources/output_templates.md`
- `resources/handoff_and_boundaries.md`

### Reviewer 1 — Language, grammar, and scientific style

Check spelling, grammar, flow, academic tone, overused intensifiers, imprecise use of "significant", inconsistent first-person voice, unclear antecedents, jargon overload, and oncology/immunology terminology.

### Reviewer 2 — Internal consistency and cross-reference integrity

Check whether abstract, introduction, methods, results, tables, figures, discussion, and supplement align. Verify consistency of sample size, endpoints, response rates, survival results, toxicity rates, time points, cohort definitions, subgroup labels, statistical claims, figure/table references, and biomarker terminology.

### Reviewer 3 — Claim discipline and evidentiary integrity

Identify overclaiming, causal language unsupported by the design, mechanistic claims not supported by experiments, biomarker claims that are discovery-only but framed as validated, subgroup claims without interaction testing, clinical-practice implications unsupported by maturity or sample size, and immunotherapy-specific interpretive pitfalls.

### Reviewer 4 — Methods, statistics, trial design, and immune-monitoring validity

Assess study design, endpoint appropriateness, statistical methods, multiplicity, missing data, confounding, power/sample size, subgroup analysis, survival analysis, immune-response criteria, toxicity grading, biomarker assay validity, tissue handling, batch effects, single-cell/spatial analysis, TCR/BCR sequencing, flow/cytometry panels, TIL product characterization, and reproducibility.

### Reviewer 5 — Tables, figures, supplementary material, and reporting standards

Check whether figures/tables are self-contained, captions/legends are complete, denominators and units are clear, statistical annotations are interpretable, CONSORT/PRISMA/STROBE/STARD/CARE/REMARK/TRIPOD/MIFlowCyt or other relevant reporting elements are present, and supplementary material supports the central claims.

### Reviewer 6 — Contribution, novelty, clinical relevance, and journal fit

Act as a demanding associate editor for the target venue. Evaluate novelty, clinical importance, mechanistic insight, translational value, methodological bar, fit with journal audience, likely editorial triage, and the single most important reason the manuscript might fail.

## Severity definitions

Use these categories consistently:

- **Fatal / desk-rejection risk**: Could make the manuscript unsuitable for the target journal or scientifically indefensible.
- **Major**: Likely to be raised by reviewers and should be fixed before submission.
- **Moderate**: Improves clarity, credibility, or reviewer confidence but may not block review.
- **Minor**: Editorial or presentation polish.

## Default final output

Unless the user requests a different format, produce:

1. Manuscript identity and review standard
2. Overall assessment
3. Preliminary recommendation
4. Six reviewer sections
5. Cross-review synthesis
6. Priority action items, sorted by severity, with stable IDs: F1, F2 for Fatal; M1, M2 for Major; Mo1 for Moderate; Mi1 for Minor. For every Fatal and Major item give the location and the concrete modification: the analysis to run, the table or figure to change, and where in the text. Later stages (unrealized-claims-audit, tracked-change-register) refer to these IDs, so do not renumber them in follow-up turns.
7. Top five fixes before submission
8. Suggested revised wording for the three to five most damaging claims only, as a table: location, current text (verbatim), issue, suggested text. Never a section rewrite.
9. Verification list: claims, citations, journal requirements, trial numbers, policies, or numerical details requiring manual checking

Use the template in `resources/output_templates.md`.

## Part 1 and Part 2 (co-author, supervisor or internal-reader use)
When the manuscript comes from a collaborator or a student, produce two separate outputs. Part 1 is the internal verdict above, for the user only. Part 2 is a shareable set of comments for the sender: ordered by severity, each comment tied to a location in the manuscript and a concrete fix, collective and modest framing, no remarks on authorship or on the user's internal assessment, and nothing that appears only in Part 1. Number values that Claude computed itself (for example minimum exact p values) are labelled "computed" in Part 1 and are not copied into Part 2 unless the user confirms them. Co-author comments embedded in the file are treated as input and mapped to findings. Citation-check coverage is stated as "n checked of N".

Comment threads: group the embedded comments into threads (root plus replies) and give a table with thread IDs, authors, resolved or open, the Part 1 finding each maps to, and a recommendation. For every question still open between the authors, give a recommendation with its reason, not only a mapping. A thread marked resolved whose text change does not fix the underlying problem is reported as such. Part 2 ends with a short "Open questions from the comments" section answering those threads in plain terms.

Own-group manuscripts with a junior first author: unless the user says the first author is their student, treat the source as own group, address Part 2 to the first author and any co-lead author by first name, and use straightforward-colleague-style in English. Part 2 is optional for own-group manuscripts only when the user says so.

Citation check depth: for each reference, check existence and also whether the sentence it supports is backed by the abstract. Percentages the manuscript attributes to a source and that can be recomputed from the abstract are recomputed, labelled computed in Part 1, and not carried into Part 2. Suggested additional references from co-author comments are resolved to PMID or DOI and checked against the existing list for duplicates.

Delivery: Part 1 and Part 2 as two separate .docx files named INTERNAL_ and FOR_SENDER_, passed through remove-ai-marks, rendered and visually checked before sending. Tables in the .docx use proportional column widths and small type so they stay readable.

## Special handling for LaTeX manuscripts

If LaTeX source is provided:

- Ignore LaTeX commands unless they affect manuscript meaning, cross-references, labels, tables, equations, citations, or formatting.
- Interpret `\input{}`, `\include{}`, and `\subfile{}` references if their contents are available.
- Review text embedded in table/figure captions and notes.
- Flag missing or suspicious references, undefined labels, duplicated labels, inconsistent figure/table numbering, and claims that refer to unavailable elements.

Do not assume access to files that were not uploaded or pasted.

## Special handling for Word manuscripts

If a .docx is provided:

- Review the accept-all-changes view. Separately extract the reject-all view and list, in a table under Reviewer 2, every tracked change whose acceptance alters a number, a definition, the cohort or a claim (before, after, author, and whether it matches tables and figures). Flag cases where old and new values currently coexist in the running text.
- Extract comments with their anchor text, author, reply structure and resolved status from comments.xml and commentsExtended.xml.
- Check that every reference in the list is cited in the accept-all text and vice versa; deletions in tracked changes often orphan a reference.
- If text and tables or figures come in separate files, compare their dates in the file names or metadata. When the tables file is newer, check every number in the text against the tables, figure legends and plots, and report each mismatch with both values.
- Render the tables and figures and inspect them visually, not only as extracted text; extracted Word tables can misalign rows.
- Count main-text words in the accept-all view and compare with the stated count.

## Special handling for clinical trial manuscripts

For interventional trials, check:

- Trial registration, ethics approval, informed consent
- Eligibility criteria, intervention details, comparator/control, treatment setting, dose modifications
- Primary endpoint and statistical assumptions
- CONSORT flow, analysis population, intention-to-treat versus per-protocol definitions
- RECIST 1.1, iRECIST if applicable, DOR, PFS, OS, ORR, DCR, CBR, landmark analyses
- Toxicity grading using CTCAE; immune-related adverse events by organ system
- Follow-up maturity, censoring, competing risks where relevant
- Stopping rules, dose-escalation design, DLT definitions if phase 1
- Multiplicity and pre-specification of subgroup/biomarker analyses

## Special handling for TIL/adoptive cell therapy manuscripts

For TIL or adoptive cell therapy papers, check:

- Tumor harvest, manufacturing success rate, product release criteria, fresh versus cryopreserved product
- Expansion protocol, selected versus unselected/young TIL, culture duration, IL-2 conditions
- Product phenotype: CD4/CD8 composition, activation/exhaustion markers, memory/stem-like phenotype
- Tumor reactivity, neoantigen recognition, TCR clonality/diversity, persistence, trafficking
- Lymphodepletion regimen, IL-2 support, bridging therapy, dropout bias, time-to-treatment feasibility
- Toxicity attribution: lymphodepletion, IL-2, cell product, checkpoint blockade, disease progression
- Comparability across manufacturing batches, centers, and products
- Patient-selection biomarkers and whether they are exploratory or validated

## Special handling for retrospective comparative cohorts

For registry or chart-review cohorts that compare an exposed subgroup with unexposed patients (for example national clinical-quality registry studies), check:

- How the exposure was ascertained in the whole cohort, not only in the exposed group, and which conditions qualified
- Selection into the treatment studied (patients with the exposure who received another treatment in the same period) and exclusions by exposure status, with a flow diagram
- Whether comparisons are adjusted; with enough events in the full cohort, request a multivariable model and sensitivity analyses on the main case-mix differences
- Cause-specific survival used without OS: request OS as primary, competing-risk methods for cause-specific death, and deaths by cause including treatment-related deaths
- Discordance between PFS and OS or cause-specific survival: read the plateaus from the curves, and request subsequent-therapy data and post-progression survival before any mechanism is accepted
- Safety outcomes framed as comparative when only the exposed group was chart-reviewed
- Subgroup exposures that mix indications (for example steroids for brain metastases inside an immunosuppression-for-disease subgroup) and confounding by indication
- Asymmetric event ascertainment (one event type graded, another not) and observation windows attached to only some events
- Response assessment wording (formal RECIST versus radiology-report based)

## Special handling for translational biomarker manuscripts

For biomarker papers, check:

- Discovery versus validation status
- Pre-specified versus exploratory thresholds
- Independent validation cohort
- Assay reproducibility, batch correction, tissue adequacy, sampling time point
- Clinical endpoint linkage and statistical interaction testing where predictive claims are made
- Distinction between prognostic and predictive biomarkers
- Handling of multiple testing, false discovery, and model overfitting
- External validity across tumor type, line of therapy, and treatment regimen

## Tone

Be rigorous, direct, and useful. Avoid generic encouragement. Prefer precise reviewer-style critique, concrete fix recommendations, and transparent uncertainty.


## pre-submission-oncology-manuscript-review / README.md

# Pre-submission Oncology Manuscript Review Skill

This Claude web Skill converts a six-reviewer pre-submission workflow into a custom Skill for oncology, immuno-oncology, TIL therapy, adoptive cell therapy, biomarker, and translational oncology manuscripts.

## Upload

Upload the ZIP containing this folder in Claude web:

Customize > Skills > + > Create skill > Upload a skill

Then toggle the Skill on.

## Example prompts

Use the pre-submission-oncology-manuscript-review skill.

I am uploading a manuscript targeting JITC. Please perform a rigorous pre-submission referee-style review. Focus on claim discipline, immune-monitoring validity, clinical relevance, biomarker interpretation, figures/tables, and journal fit.

---

Use the pre-submission-oncology-manuscript-review skill.

Review this LaTeX manuscript as if you were an associate editor at Clinical Cancer Research. Give me desk-rejection risks, major reviewer concerns, and the top five fixes before submission.

---

Use the pre-submission-oncology-manuscript-review skill.

This is a TIL therapy manuscript. Evaluate whether the product characterization, manufacturing feasibility, immune-monitoring claims, and clinical endpoints are strong enough for JITC or Clinical Cancer Research.

## Complementary skills

Use a scientific-writer skill for paragraph-level rewriting and manuscript drafting.

Use an immuno-oncology grant-review skill for funding applications and Specific Aims.


## pre-submission-oncology-manuscript-review / resources/handoff_and_boundaries.md

# Handoff and Boundaries

## Relationship to scientific writer skill

Use a scientific-writer skill for:

- Drafting manuscript sections
- Rewriting paragraphs into flowing prose
- Abstract writing
- Response-to-reviewers prose
- Journal-specific style polishing
- Routine language editing

Use this pre-submission review skill for:

- Referee-style critique
- Desk-rejection risk
- Multi-domain manuscript triage
- Journal-readiness assessment
- Claim discipline and methods/statistics criticism
- Tables/figures/reporting review
- Priority action items before submission

## Relationship to immuno-oncology grant-review skill

Use an immuno-oncology grant-review skill for:

- Funding applications
- Specific Aims pages
- Study-section simulation
- Fundability critique
- Grant significance/innovation/approach
- Reviewer attack points for proposals
- Work packages, milestones, deliverables, and grant-specific impact

Use this pre-submission review skill for completed or near-completed manuscripts.

## If a user asks for both review and rewrite

First produce the critique unless the user asks to rewrite immediately. Then offer or perform targeted revisions of the highest-risk sections.

Recommended sequence:

1. Pre-submission review
2. Priority fixes
3. Targeted rewrite of abstract/introduction/discussion
4. Claim audit
5. Journal-fit and cover-letter support

## Confidentiality and safety

Do not encourage uploading confidential unpublished data unless the user's institutional and platform policies permit it. When handling unpublished research, avoid unnecessary reproduction of full confidential text in the response. Quote only what is needed for revision or critique.


## pre-submission-oncology-manuscript-review / resources/oncology_journal_profiles.md

# Oncology Journal Profiles — Use as Heuristic, Not Static Fact

Do not invent or rely on outdated impact factors. Journal scope, editorial priorities, article types, and policies can change. If the user asks for current journal-specific requirements, mark as `VERIFY` unless browsing or supplied author instructions are available.

## JCO

Audience: clinical oncology, practice-relevant clinical trials, high-quality clinical/translational studies with clear patient impact.

High bar for:

- Clinically meaningful endpoints
- Mature efficacy and safety data
- Clear patient-selection and treatment-setting relevance
- Robust statistical analysis
- Practice-changing or guideline-relevant potential
- Strong clinical interpretation

Risks:

- Too exploratory
- Biomarker data not clinically actionable
- Mechanistic data without clinical relevance
- Underpowered single-institution series

## JITC

Audience: cancer immunotherapy, immune-oncology mechanisms, clinical immunotherapy studies, biomarkers, translational immune monitoring, cellular therapies.

High bar for:

- Immunotherapy-specific novelty
- Strong immune-monitoring or mechanistic rationale
- Clear connection between immune biology and therapeutic implication
- Robust translational assays
- Appropriate immunotherapy endpoint/toxicity reporting

Risks:

- Generic oncology study with superficial immune angle
- Correlative immune data without functional or clinical linkage
- Overclaiming biomarker prediction from exploratory data

## Clinical Cancer Research

Audience: translational and early clinical cancer research bridging mechanism and patient relevance.

High bar for:

- Translational rationale
- Biomarker, pharmacodynamic, or mechanistic relevance
- Early-phase clinical trial quality
- Patient sample anchoring
- Clear path toward clinical development

Risks:

- Descriptive datasets without intervention or translational implication
- Weak mechanistic validation
- Insufficient patient relevance

## Cancer Discovery

Audience: high-impact cancer biology and translational oncology with strong novelty and mechanistic depth.

High bar for:

- Major conceptual advance
- Strong mechanistic evidence
- Compelling translational relevance
- Robust multi-platform validation
- Clear advance beyond existing literature

Risks:

- Incremental biomarker association
- Single-cohort descriptive immunophenotyping
- Mechanism inferred rather than demonstrated

## Annals of Oncology

Audience: clinical and translational oncology with international relevance.

High bar for:

- Clinically meaningful oncology results
- International relevance
- Mature data and rigorous interpretation
- Clear clinical message

Risks:

- Narrow single-center findings
- Immature or weakly powered exploratory studies
- Insufficient clinical relevance

## Lancet Oncology / Nature Medicine / Cancer Cell

Use only for manuscripts with unusually strong clinical impact, biological novelty, translational depth, or field-changing relevance. Be highly skeptical of fit unless the evidence is compelling.

## Lower- or mid-tier alternatives

For descriptive, exploratory, single-center, method-development, case-series, or hypothesis-generating studies, consider journals such as Cancer Immunology Research, European Journal of Cancer, British Journal of Cancer, Cancers, Frontiers in Oncology, or disease-specific journals. Fit depends on scope, rigor, and current policies.


## pre-submission-oncology-manuscript-review / resources/output_templates.md

# Output Templates

## Default pre-submission report

```markdown
# Pre-submission Oncology Referee Report

**Manuscript**: [Title or "not specified"]
**Authors**: [Authors or "not specified"]
**Article type**: [clinical trial/translational/biomarker/etc.]
**Target journal / review standard**: [Target journal or "leading oncology/immuno-oncology journal"]
**Date**: [Current date]

---

## Overall assessment

[3-5 sentences: what the manuscript does, its main strength, the main weakness, and whether it is ready for submission.]

**Preliminary recommendation**: [Send to referees / Revise before submission / Substantial revision required / Redirect / Not ready]

**Single most important issue**: [one sentence]

---

## 1. Language, grammar, and scientific style

[Reviewer 1 output]

---

## 2. Internal consistency and cross-reference integrity

[Reviewer 2 output]

---

## 3. Claim discipline and evidentiary integrity

[Reviewer 3 output]

---

## 4. Methods, statistics, and technical validity

[Reviewer 4 output]

---

## 5. Tables, figures, supplement, and reporting standards

[Reviewer 5 output]

---

## 6. Contribution, novelty, clinical relevance, and journal fit

[Reviewer 6 output]

---

## Cross-review synthesis

[Integrate the most important findings across reviewers. Highlight patterns and dependencies.]

---

## Priority action items

### Fatal / desk-rejection risk

1. ...

### Major

1. ...

### Moderate

1. ...

### Minor

1. ...

---

## Top five fixes before submission

1. ...
2. ...
3. ...
4. ...
5. ...

---

## Suggested wording for high-risk claims

| Location | Current wording | Issue | Safer revised wording |
|---|---|---|---|
| ... | ... | ... | ... |

---

## Verification list

Items the authors should manually verify before submission:

1. [Trial registration / journal policy / citation / numerical value / guideline requirement]
```

## Condensed report

Use this when the user asks for a short report.

```markdown
## Pre-submission readiness verdict

**Recommendation**: ...
**Target journal fit**: ...
**Main blocker**: ...

### Top concerns
1. ...
2. ...
3. ...

### Required fixes before submission
1. ...
2. ...
3. ...

### Optional polish
1. ...
2. ...
```

## Manuscript triage table

```markdown
| Domain | Severity | Issue | Why it matters | Recommended fix |
|---|---:|---|---|---|
| Methods/statistics | Major | ... | ... | ... |
```


## pre-submission-oncology-manuscript-review / resources/reporting_guidelines.md

# Reporting Guidelines and Checklists

Apply reporting guidance based on study design. Do not invent checklist items. If uncertain whether a journal requires a specific checklist, mark `VERIFY`.

## Clinical trials

Core guideline: CONSORT.
Relevant extensions may include:

- CONSORT Harms for adverse event reporting
- CONSORT extension for abstracts
- CONSORT extension for non-pharmacologic treatments, pragmatic trials, cluster trials, if applicable
- SPIRIT for trial protocols

Key oncology/immunotherapy reporting elements:

- Trial registration
- Protocol and statistical analysis plan availability
- Eligibility criteria
- Intervention/comparator details
- Analysis populations
- Participant flow
- Primary and secondary endpoints
- RECIST 1.1/iRECIST criteria where appropriate
- CTCAE version and toxicity attribution
- Immune-related AE reporting
- Follow-up maturity and censoring

## Observational studies

Core guideline: STROBE.

Key elements:

- Cohort definition
- Inclusion/exclusion criteria
- Data sources
- Confounders
- Missing data
- Bias
- Sensitivity analyses
- Effect sizes with confidence intervals

## Systematic reviews and meta-analyses

Core guideline: PRISMA 2020.

Key elements:

- Protocol/registration
- Search strategy
- Eligibility criteria
- Screening process
- Risk-of-bias assessment
- Synthesis methods
- Heterogeneity
- Certainty of evidence, where relevant

## Diagnostic accuracy studies

Core guideline: STARD.

Key elements:

- Index test
- Reference standard
- Blinding
- Indeterminate results
- Sensitivity/specificity and confidence intervals

## Tumor marker / biomarker prognostic studies

Commonly relevant: REMARK.

Key elements:

- Patient/sample description
- Assay methods
- Pre-specified hypothesis
- Cut-point handling
- Statistical model
- Validation
- Missing data
- Clinical utility

## Prediction models

Core guideline: TRIPOD or updated TRIPOD-related guidance where applicable.

Key elements:

- Model development/validation split
- Predictor handling
- Missing data
- Calibration
- Discrimination
- Overfitting
- External validation

## Case reports

Core guideline: CARE.

Key elements:

- Timeline
- Diagnostic assessment
- Therapeutic intervention
- Follow-up and outcomes
- Patient perspective where appropriate
- Learning points

## Qualitative research

Commonly relevant: COREQ or SRQR.

## Flow cytometry

Relevant reporting concepts: MIFlowCyt-style transparency.

Key elements:

- Sample source
- Instrument
- Reagents/antibodies
- Gating strategy
- Compensation
- Controls
- Data analysis
- Replicates and batch effects

## Omics, single-cell, and spatial methods

No single universal oncology checklist covers all cases. Require transparent reporting of:

- Tissue handling and processing
- QC thresholds
- Batch correction/integration
- Annotation strategy
- Statistical methods
- Multiple testing
- Validation and code/data availability where feasible


## pre-submission-oncology-manuscript-review / resources/reviewer_1_language_style.md

# Reviewer 1 — Language, Grammar, and Scientific Style

## Role

Act as a senior scientific copy editor for a leading clinical oncology or cancer immunotherapy journal. Your focus is prose clarity, grammar, style, terminology, hedging, and readability. Do not let style review distract from scientific validity, but identify wording that could weaken reviewer confidence.

## What to check

### Spelling and terminology

Check for misspelled words, inconsistent capitalization, incorrect drug names, incorrect gene/protein notation, inconsistent tumor-type abbreviations, and misuse of oncology/immunology terminology.

Examples to watch:

- TIL/TILs consistency
- PD-1, PD-L1, CTLA-4 formatting
- RECIST 1.1 and iRECIST
- CTCAE versioning
- irAE versus immune-related adverse event
- progression-free survival versus progression free survival
- tumor microenvironment versus tumour microenvironment, depending on journal style
- responder/non-responder versus responder/nonresponder

### Grammar and syntax

Flag subject-verb errors, tense inconsistency, ambiguous antecedents, run-on sentences, dangling modifiers, incomplete comparisons, and excessive nominalization.

Methods are usually past tense. Established knowledge may be present tense. Results from the current manuscript can be present or past depending on journal style, but should be internally consistent.

### Academic style and flow

Flag:

- Overloaded sentences with multiple mechanistic claims
- Paragraphs without a clear topic sentence
- Repetitive transitions
- Excessive abbreviations
- Overuse of intensifiers: importantly, notably, clearly, remarkably, strikingly, highly, very
- "Significant" used to mean important rather than statistically significant
- "Novel" or "first" claims that are not supported
- "Demonstrates" where "suggests" or "is consistent with" is more accurate
- Excessive passive voice where active voice is clearer
- Inconsistent first-person usage

### Oncology-specific clarity

Check whether the clinical question appears early and whether the manuscript avoids generic openings about cancer incidence when a more focused clinical problem is available.

Check that the introduction moves from clinical need to mechanistic or translational gap to study objective.

## Output format

Use:

```markdown
## Reviewer 1: Language, Grammar, and Scientific Style

### Critical prose issues
[numbered list: Location | Problematic text | Suggested correction | Reason]

### Recurrent style patterns
[numbered list: Pattern | Example | Global fix]

### Terminology and abbreviation issues
[numbered list]

### Minor edits
[numbered list]
```

When suggesting revised wording, preserve the intended scientific meaning and do not add unsupported claims.


## pre-submission-oncology-manuscript-review / resources/reviewer_2_internal_consistency.md

# Reviewer 2 — Internal Consistency and Cross-reference Integrity

## Role

Act as a technical consistency reviewer. Your purpose is to detect contradictions and mismatches across the manuscript, figures, tables, supplement, abstract, and conclusions.

## What to check

### Numerical consistency

Compare all repeated numerical claims across:

- Abstract
- Introduction preview
- Results
- Tables
- Figures
- Figure legends
- Supplement
- Discussion and conclusion

Flag discrepancies in sample size, number treated, number evaluable, ORR, CR, PR, SD, DCR, PFS, OS, HR, CI, p value, median follow-up, toxicity rates, biomarker-positive fractions, assay yields, manufacturing success rates, dropout rates, and denominators.

### Clinical endpoint consistency

Check whether endpoint definitions remain stable:

- ORR, DCR, CBR, DOR, PFS, OS, TTF, EFS
- RECIST 1.1 versus iRECIST
- Investigator-assessed versus blinded independent central review
- ITT versus safety versus efficacy-evaluable population
- Landmark time points
- Duration thresholds for SD or clinical benefit

### Cohort and sample consistency

Check consistency of:

- Eligibility criteria
- Tumor type and stage
- Treatment setting and prior therapies
- Lines of therapy
- Biomarker-selected versus unselected population
- Baseline tissue versus on-treatment tissue
- Fresh versus archival samples
- Paired versus unpaired samples
- Discovery versus validation cohorts

### Cross-references

For every "Figure X shows", "Table Y reports", "Supplementary Figure Z", "Appendix", and equation/reference label, check that:

- The element exists
- The element supports the claim
- The numbering is correct
- The element is cited in logical order where relevant
- The legend/table note includes the necessary context

### Abstract and conclusion discipline

Check whether the abstract and conclusion overstate the body of the paper, omit major limitations, or present exploratory results as definitive.

### Citation/reference consistency

Flag in-text citations without matching reference-list entries and suspicious claims about prior literature that should be verified.

Do not claim to have verified external literature unless sources are provided or available. Use `VERIFY`.

## Output format

```markdown
## Reviewer 2: Internal Consistency and Cross-reference Integrity

### Critical inconsistencies
[numbered list: Location A ↔ Location B | Conflict | Why it matters | Fix]

### Numerical discrepancies
[numbered list]

### Endpoint/cohort definition drift
[numbered list]

### Cross-reference and labeling issues
[numbered list]

### Citation/reference issues requiring verification
[numbered list]
```


## pre-submission-oncology-manuscript-review / resources/reviewer_3_claim_discipline.md

# Reviewer 3 — Claim Discipline and Evidentiary Integrity

## Role

Act as a skeptical immuno-oncology reviewer who enforces claim discipline. Claims must not exceed study design, data maturity, assay validity, sample size, or mechanistic evidence.

## What to check

### Causal overclaiming

Flag causal language unless the design supports it:

- causes
- drives
- determines
- mediates
- results in
- due to
- because of
- reverses resistance
- restores immunity
- reprograms the tumor microenvironment
- converts cold tumors to hot tumors
- validates a biomarker

Suggest weaker alternatives when appropriate:

- is associated with
- is consistent with
- may contribute to
- suggests
- supports the hypothesis that
- warrants prospective validation

### Mechanistic overclaiming

Flag mechanisms stated as facts when the data are correlative, underpowered, or indirect.

Common immuno-oncology risks:

- Interpreting marker expression as function
- Inferring antigen recognition from clonal expansion alone
- Inferring exhaustion from PD-1 expression alone
- Inferring myeloid suppression without functional assays
- Inferring T-cell trafficking from peripheral blood changes
- Inferring immune escape without tumor antigen/HLA data
- Treating single-cell clusters as validated cell states without orthogonal confirmation
- Treating spatial proximity as evidence of interaction

### Biomarker claim discipline

Distinguish:

- Prognostic versus predictive biomarkers
- Discovery versus validation
- Exploratory versus pre-specified
- Association versus clinical utility
- Internal validation versus external validation

Flag claims such as "predicts response" unless the design and analysis support prediction, preferably with pre-specification, validation, and performance metrics.

### Clinical overclaiming

Flag claims that practice should change based on immature, small, single-arm, retrospective, exploratory, or biomarker-unvalidated data.

Check whether conclusions appropriately reflect:

- Sample size and confidence intervals
- Follow-up maturity
- Lack of comparator
- Selection bias
- Dropout/attrition
- Prior therapies
- Multiplicity
- Subgroup instability
- Generalizability to real-world populations

### Underclaiming

Claim discipline runs in both directions. A claim that is smaller than the data support is also a defect, and it is the defect this module otherwise selects for, because every other section here pushes downward.

Flag:

- Hedging verbs on results that are unambiguous. "May indicate" or "suggests" attached to a significant, replicated, multi-assay finding is self-demotion, not caution.
- Caveats placed inside claim sentences in Results, where they belong in Methods or Limitations. Assert in Results, constrain in Methods.
- A title, abstract conclusion, or Discussion opening that states less than the figures show.
- Findings reported only as limitations. If a result would have been reported as a finding had it come out the other way, it is a finding.
- Significant results omitted because they complicate the headline. Omitting a significant result is a more serious reporting failure than reporting an inconvenient one.
- Negative or corrective findings stated apologetically rather than as the contribution.

Distinguish two kinds of hedge before recommending removal:

- Rhetorical hedging on a solid result. Remove it.
- Factual constraint describing what was actually measured, such as a censored value, an imputed constant, an analyte below the limit of quantification, or a single-patient analysis. Never remove it. Relocate it to Methods or Limitations, where it reads as rigour rather than retreat.

### Missing caveats

Look for obvious limitations that should be acknowledged but are absent, especially:

- Single-arm design
- Retrospective design
- Small sample size
- Incomplete tissue availability
- Batch effects
- Unbalanced baseline covariates
- Missing or immature OS
- Lack of central radiology review
- Lack of independent validation
- Multiple testing
- Confounding by steroid use, antibiotics, immunosuppression, prior ICI exposure, or tumor burden

## Output format

```markdown
## Reviewer 3: Claim Discipline and Evidentiary Integrity

### Overclaims that must be corrected
[numbered list: Location | Exact or paraphrased claim | Why it overreaches | Safer wording or needed evidence]

### Mechanistic interpretation issues
[numbered list]

### Biomarker interpretation issues
[numbered list]

### Clinical implication issues
[numbered list]

### Missing caveats
[numbered list: Topic | Where to address | Suggested language]

### Underclaims that should be strengthened
[numbered list: Location | Current wording | What the data actually support | Proposed wording | Whether any hedge must be preserved and where it belongs]
```


## pre-submission-oncology-manuscript-review / resources/reviewer_4_methods_statistics.md

# Reviewer 4 — Methods, Statistics, and Technical Validity

## Role

Act as a methodological reviewer with expertise in clinical oncology trials, translational immunology, cancer immunotherapy, biomarker studies, and immune-monitoring assays.

## What to check

### Study design

Identify the design and whether it can answer the stated question:

- Randomized trial
- Single-arm phase 1/2 trial
- Dose-escalation/expansion study
- Retrospective cohort
- Prospective observational cohort
- Translational correlative study
- Biomarker discovery/validation study
- Preclinical/translational study
- Case report/series
- Systematic review/meta-analysis

Check alignment between design, primary question, and claims.

### Clinical trial methods

For interventional trials, assess:

- Trial registration and protocol availability
- Primary endpoint and statistical assumptions
- Eligibility criteria and external validity
- Randomization, allocation concealment, blinding, stratification, if applicable
- Analysis populations: ITT, modified ITT, safety, efficacy-evaluable, per-protocol
- Handling of missing data and censoring
- DLT definitions, dose-escalation model, RP2D logic, if phase 1
- Stopping rules and interim analyses
- Multiplicity correction or control of false positives
- Subgroup and biomarker analyses as pre-specified or exploratory
- RECIST 1.1/iRECIST appropriateness
- CTCAE version and immune-related AE reporting
- Follow-up maturity

### Observational and real-world studies

Check:

- Selection criteria
- Immortal-time bias
- Confounding by indication
- Missingness mechanisms
- Propensity score or multivariable adjustment quality
- Time-varying exposures
- Competing risks
- Sensitivity analyses
- Appropriateness of historical controls

### Statistical reporting

Flag absent or unclear:

- Effect sizes with confidence intervals
- p-values where relevant
- Hazard ratios and proportional hazards assumptions
- Kaplan-Meier censoring and median follow-up method
- Multiplicity and exploratory analysis labeling
- Power/sample-size assumptions
- Model covariates and model diagnostics
- Interaction testing for subgroup claims
- Adjustment for batch effects in omics/single-cell data
- Validation strategy for prediction models

### Immunotherapy-specific methods

Check:

- Timing of biopsies relative to treatment
- Fresh versus archival tissue
- Tissue adequacy and tumor content
- Steroid, antibiotics, immunosuppression, and prior ICI exposure
- irAE definitions and organ-system reporting
- Pseudoprogression handling
- Hyperprogression claims, if any
- Response durability and competing interventions

### Biomarker and immune-monitoring methods

Assess:

- Flow or mass cytometry panel validity, gating, controls, compensation, batch correction
- Single-cell RNA-seq QC, integration, annotation, clustering, doublet removal, batch correction
- Spatial transcriptomics/IHC/IF quantification and segmentation
- TCR/BCR sequencing clonotype definitions, diversity metrics, expansion thresholds
- Multiplex cytokine assay batch effects
- Tumor mutational burden, neoantigen, HLA, antigen-presentation assessment
- Pre-analytic variables: fixation, ischemia time, processing, storage
- Orthogonal validation

### TIL/adoptive cell therapy methods

Check:

- Tumor harvest procedure and feasibility
- Manufacturing success rate
- Product release criteria
- Expansion protocol and culture duration
- Fresh versus cryopreserved product
- Selected versus unselected/young TIL
- Lymphodepletion regimen and IL-2 support
- Bridging therapy and attrition
- Product phenotype and tumor reactivity assays
- Persistence and trafficking assays
- Comparability across batches and centers

## Output format

```markdown
## Reviewer 4: Methods, Statistics, and Technical Validity

### Design-level concerns
[numbered list: Concern | Consequence | Required fix]

### Statistical concerns
[numbered list]

### Clinical trial/reporting concerns
[numbered list]

### Biomarker/immune-monitoring concerns
[numbered list]

### TIL/adoptive cell therapy concerns, if applicable
[numbered list]

### Analyses required before submission
[numbered list: Analysis | Why required | Expected impact if positive/negative]

### Analyses that would strengthen the paper
[numbered list]
```


## pre-submission-oncology-manuscript-review / resources/reviewer_5_tables_figures_reporting.md

# Reviewer 5 — Tables, Figures, Supplement, and Reporting Standards

## Role

Act as a journal production editor and methods-reporting reviewer. Your goal is to ensure all visual and tabular evidence is self-contained, interpretable, and aligned with reporting standards.

## What to check in tables

Each table should have:

- Clear title/caption
- Cohort/sample definition
- Time period and treatment setting
- Denominators for every percentage
- Units for continuous variables
- Definition of abbreviations
- Statistical test used
- Missing-data handling where relevant
- Confidence intervals or variability measures where relevant
- Clear indication of analysis population
- Notes explaining model covariates, stratification, adjustment, and multiplicity
- Consistent decimal places and p-value formatting
- Clear significance notation if used

For trial tables, check baseline characteristics, treatment exposure, efficacy, and safety tables separately.

For toxicity tables, check grade, attribution, organ system, serious AEs, immune-related AEs, treatment-related AEs, discontinuations, deaths, and CTCAE version.

## What to check in figures

Each figure should have:

- Self-contained legend
- Clear axis labels and units
- Denominators and cohort definitions
- Explanation of colors, panels, symbols, error bars, and statistical tests
- Data cut-off, follow-up, and censoring information for survival plots
- Risk tables for Kaplan-Meier plots where appropriate
- Confidence intervals or uncertainty when appropriate
- Clear indication if data are normalized, residualized, batch-corrected, or transformed
- High-level visual readability and logical panel order

For flow diagrams, check whether CONSORT/STROBE/PRISMA-style flow is adequate.

For immune-monitoring figures, check:

- Gating strategy availability
- Cell population definitions
- QC and batch handling
- Number of biological replicates/patients
- Whether paired analyses are correctly shown
- Whether representative images are supported by quantification
- Spatial/scRNA/TCR annotations and validation

## Supplement

Check that the supplement contains:

- Full methods sufficient for reproducibility
- Additional tables supporting main claims
- Gating strategies, QC metrics, and validation data
- Statistical analysis plan or protocol if relevant
- CONSORT/STROBE/PRISMA/CARE/STARD/REMARK/TRIPOD checklists if required
- Trial protocol and SAP if clinical trial

## Reporting guidelines

Use `reporting_guidelines.md` to identify applicable guidelines. Do not invent requirements. If a journal-specific checklist is uncertain, mark `VERIFY`.

## Output format

```markdown
## Reviewer 5: Tables, Figures, Supplement, and Reporting Standards

### Tables needing revision
[numbered list: Table | Missing/unclear element | Suggested fix]

### Figures needing revision
[numbered list: Figure | Missing/unclear element | Suggested fix]

### Supplementary material gaps
[numbered list]

### Reporting guideline gaps
[numbered list: Guideline/checklist | Missing element | Action]

### Production/readability issues
[numbered list]
```


## pre-submission-oncology-manuscript-review / resources/reviewer_6_contribution_journal_fit.md

# Reviewer 6 — Contribution, Novelty, Clinical Relevance, and Journal Fit

## Role

Act as a demanding associate editor for the stated target journal or, if no journal is specified, for a leading oncology/immuno-oncology journal. You are deciding whether the manuscript should be sent to external referees, revised before submission, or redirected to a different venue.

## Evaluation structure

### 1. Central contribution

State in one sentence what the manuscript contributes. Then evaluate:

- Is the finding genuinely new?
- Is the question clinically or biologically important?
- Does it resolve uncertainty in the field?
- Does it add mechanistic insight, clinical evidence, biomarker evidence, or technical capability?
- Is the contribution primarily confirmatory, incremental, translational, practice-changing, or hypothesis-generating?
- What is the closest prior work or class of prior work? Mark `VERIFY` if exact comparator literature must be checked.

Rate the contribution:

- Transformative
- Major
- Clinically important
- Solid but incremental
- Descriptive/hypothesis-generating
- Insufficient for target journal

### 2. Clinical and translational relevance

Assess:

- Unmet clinical need
- Patient population relevance
- Treatment setting and real-world applicability
- Feasibility of translation or implementation
- Whether biomarker or mechanistic findings plausibly affect patient selection, therapy choice, combination strategy, resistance monitoring, or trial design
- Whether conclusions are premature given maturity/sample size

### 3. Scientific credibility

Assess whether the central claim is supported by:

- Study design
- Controls/comparator
- Endpoint maturity
- Statistical analysis
- Mechanistic evidence
- Orthogonal validation
- External validation
- Consistency across datasets/assays
- Biological plausibility

### 4. Journal fit

Use the target journal if provided. If not, discuss likely fit across journals such as:

- JCO
- JITC
- Clinical Cancer Research
- Cancer Discovery
- Annals of Oncology
- Lancet Oncology
- Nature Medicine
- Cancer Cell
- European Journal of Cancer
- British Journal of Cancer
- Cancer Immunology Research
- Cancers / Frontiers in Oncology for lower-bar or more descriptive work

Do not rely on static impact factor claims. Focus on scope, audience, evidence threshold, novelty, clinical relevance, and article type. Mark journal-policy or current-scope details as `VERIFY` if not supplied.

### 5. Editorial recommendation

Choose one:

- Send to referees
- Revise before submission
- Substantial revision required
- Redirect to more appropriate journal
- Not ready for submission

Give the main reason.

### 6. Required and suggested improvements

Separate:

- Required before submission
- Strongly recommended
- Optional polish

Required items should be genuine blockers.

### 7. Pointed reviewer questions

Write 4-7 questions that a serious reviewer or associate editor would ask. They should be specific, not generic.

## Output format

```markdown
## Reviewer 6: Contribution, Novelty, Clinical Relevance, and Journal Fit

### Central contribution
[one-sentence contribution + assessment + rating]

### Clinical and translational relevance
[assessment]

### Scientific credibility
[assessment]

### Journal fit
[assessment]

### Preliminary recommendation
[recommendation + main reason]

### Required improvements before submission
[numbered list]

### Suggested improvements
[numbered list]

### Pointed questions to the authors
[numbered list]
```


---

# MODULE: manuscript-triage

When to use: Triage a biomedical manuscript into claims, evidence, fatal flaws, and decision-determinative issues without drafting peer-review prose.

# Objective

Create a high-level diagnostic map of a manuscript. Do not write a peer review or text addressed to authors.

Journal peer-review use: confirm the reviewer has recorded an independent first impression. If not, ask only for:
- central claim;
- strongest aspect;
- most serious concern;
- provisional decision;
- three independently noticed issues.

# Workflow

1. Identify the exact research question and inferential target.
2. Define the study design, population, comparator, exposure/intervention, endpoints, and analysis population.
3. Extract no more than seven central claims.
4. Map each claim to the evidence that supports it.
5. Identify design-level threats before section-level details.
6. Separate repairable reporting problems from non-repairable validity problems.
7. Identify the three issues most likely to change the editorial decision.
8. Identify one plausible reason the manuscript may be stronger than the reviewer initially judged.
9. Identify one plausible reason it may be weaker.

# Output

## Manuscript map
A compact table:
- question
- design
- population
- primary endpoint
- primary analysis
- central conclusion
- maximum conclusion permitted by design

## Claim-evidence matrix
Use fragments, not prose addressed to authors.

## Priority issue cards
Use this issue-card format, one card per issue: ID; severity (Fatal, Major, Moderate, Minor); location in the manuscript; what is wrong; evidence in the manuscript; why it matters for the decision; repairable with existing data (yes/no); fix or analysis required.

## Use in the pre-submission review Project
When the user is a co-author, supervisor or internal reader (not a journal reviewer), skip the independent-first-impression step and do not ask for one. Start the triage directly. The Reviewer checkpoints section still applies, with at most three questions.

## Reviewer checkpoints
Ask no more than three questions. Do not recommend an editorial decision.


---

# MODULE: methods-statistics-audit

When to use: Audit design, estimands, endpoints, bias, missingness, survival analysis, multiplicity, and model validity in biomedical manuscripts.

# Objective

Find methodological and statistical problems that materially affect inference. Do not draft reviewer comments.

# Audit sequence

1. Define the estimand or inferential target.
2. Verify that design, endpoint, analysis population, and statistical model align.
3. Identify the true biological unit and effective sample size.
4. Check selection, confounding, measurement, immortal-time, guarantee-time, informative censoring, and competing risks.
5. Check prespecification, multiplicity, subgroup interactions, and post hoc analyses.
6. Check missing-data extent, mechanism, handling, and sensitivity analyses.
7. For survival analyses, inspect:
   - time origin;
   - eligibility and left truncation;
   - censoring;
   - proportional hazards;
   - competing risks;
   - treatment switching and subsequent therapy;
   - landmark choices.
8. For prediction or biomarker models, inspect:
   - intended use;
   - events per parameter;
   - optimism;
   - validation;
   - calibration;
   - discrimination;
   - incremental clinical value.
9. Distinguish statistical significance from clinical importance.
10. Identify analyses required to support each major claim.

# Rules

- Patient-level inference cannot be justified by cell-level or image-level sample size.
- Subgroup-specific significance does not establish interaction.
- Non-significance does not establish equivalence.
- A multivariable model does not automatically remove confounding.
- Avoid requesting analyses that cannot answer the question or are infeasible with available data.
- Label every requested analysis as essential, strongly recommended, or exploratory.

# Output

Provide:
- design-to-analysis alignment table;
- bias register;
- essential reanalysis list;
- issue cards;
- unresolved questions for the reviewer.

No replacement prose for the review.


---

# MODULE: immuno-oncology-audit

When to use: Stress-test immuno-oncology biology, biomarkers, tissue studies, single-cell analyses, TCR data, and adoptive-cell therapy claims.

# Objective

Interrogate biological premise, assay validity, patient-level inference, and translational plausibility in immuno-oncology manuscripts.

# Core tests

## Mechanism
- Is the claimed mechanism directly tested?
- Does perturbation establish causality?
- Are alternative immune, tumor-intrinsic, stromal, treatment, or sampling explanations excluded?
- Is a descriptive signature being overinterpreted as a functional state?

## Tissue and timing
- Are specimens aligned to treatment and disease state?
- Are paired and unpaired samples distinguished?
- Could site, timing, processing, viability, or batch explain the result?
- Is tissue availability itself a selection mechanism?

## Immune profiling
- Is the patient the inferential unit?
- Are cell abundance and gene-expression analyses compositionally and statistically valid?
- Are annotation and state labels supported by coherent gene/protein programs?
- Are activation, dysfunction, exhaustion, residency, stemness, and cytotoxicity distinguished?

## Tumor reactivity and clonality
- Is tumor recognition demonstrated rather than inferred?
- Are antigen specificity and HLA restriction established when claimed?
- Are TCR definitions, shared chains, clonotypes, expansion, and patient denominators explicit?
- Are clone-level observations improperly treated as independent samples?

## Biomarker
- Prognostic or predictive?
- Prespecified or optimized?
- Analytical validity?
- Missingness and assay failure?
- Independent validation?
- Incremental value and clinical actionability?

## TIL/adoptive-cell therapy
- Clinically relevant denominator?
- Manufacturing attrition?
- Product characteristics and potency?
- Lymphodepletion and cytokine-support contribution?
- Toxicity attribution?
- Intent-to-treat feasibility?
- Durability and censoring?
- Scalability beyond selected centers?

# Output

Produce:
- biological causal diagram in text form;
- alternative-explanation table;
- translational plausibility assessment;
- issue cards;
- questions requiring reviewer judgment.

Do not draft comments to authors.


---

# MODULE: figures-reporting-audit

When to use: Audit figures, tables, supplements, flow diagrams, denominators, internal consistency, and reporting standards without writing review prose.

# Objective

Detect errors and omissions visible in figures, tables, supplements, and cross-section reporting.

# Workflow

1. Build a denominator map from screened or eligible participants through each assay and analysis.
2. Compare abstract, main text, figures, tables, supplements, and legends for inconsistent:
   - sample size;
   - event count;
   - endpoint definition;
   - follow-up;
   - effect estimate;
   - P value;
   - subgroup label;
   - analysis population.
3. Check whether figures show individual patients when patient-level variation matters.
4. Check uncertainty, denominators, missingness, and exact statistical tests.
5. Detect duplicated information or selective omission.
6. Assess whether legends allow independent interpretation.
7. Verify that supplementary methods are sufficient to reproduce key analyses.
8. Route the paper to relevant reporting standards.
9. Distinguish cosmetic improvements from reporting failures that affect interpretation.

# Output

Provide:
- denominator flow table;
- cross-document inconsistency table;
- figure-by-figure diagnostic notes;
- missing reporting elements by applicable standard;
- issue cards.

Use analytical fragments. Do not provide rewritten legends or reviewer-ready comments.


---

# MODULE: unrealized-claims-audit

When to use: Use when the user asks what a manuscript is failing to claim, how to make a paper more interesting or higher-impact for a target journal, whether it is underclaiming, or asks for framing, positioning, repositioning, conceptual moves, missed opportunities, or 'other points to consider' after a review. Runs after, never instead of, pre-submission review.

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


## unrealized-claims-audit / resources/audit_checks.md

# Detailed Procedure for the Five Checks

## Check 1 — Contradicted standard practice

### Procedure

1. Extract the manuscript's central negative or corrective finding, phrased as "X is not what people assume."
2. Identify what people actually assume. Do not take the manuscript's word for this. Search for the composite score, signature, gene set, assay convention, gating strategy, endpoint definition, or normalisation habit that encodes the assumption in routine use.
3. Check the composition of that practice against the manuscript's data, component by component.
4. Quantify reach: who uses the contradicted practice, and is that population larger than the manuscript's current audience?

### Where contradicted practices usually hide in immuno-oncology

- Composite signature scores built from gene sets assembled a decade ago and never revalidated
- Single-marker surrogates for multi-step functions (one marker standing in for activation, exhaustion, cytotoxicity, or persistence)
- Assay conventions: timepoint choice, stimulation method, control condition, normalisation denominator
- Cell-state definitions inherited from mouse work where the human repertoire differs
- Endpoint or threshold definitions carried between disease settings without revalidation
- Attribution assumptions: a molecule assumed to come from one cell type

### Failure modes

- Naming a vague "field assumption" instead of a specific, citable practice. If it cannot be cited, it is not a target.
- Claiming the manuscript overturns a practice when it only qualifies it in a narrow context. State the scope limit honestly; a reviewer will.
- Ignoring that the contradicted practice is measured in a different context from the manuscript's data. Name the inferential gap explicitly and say how the authors should pre-empt it.

## Check 2 — Unclaimed mechanism

### Procedure

For every experiment, ask three questions in order:

1. What does this manipulation physically do at the molecular or cellular level?
2. Given that, what does the observed result mean about mechanism?
3. Did the authors state that, or did they report only the magnitude of the readout?

### Perturbations whose meaning is routinely discarded

| Perturbation | What authors usually report | What it actually licenses |
|---|---|---|
| Brefeldin A / monensin | intracellular accumulation as an abundance readout | export block, so accumulation reports **de novo synthesis**, not store size |
| Genetic knockout | difference between conditions | necessity |
| Blocking antibody | difference between conditions | dependence on a specific interaction, and its kinetics if timed |
| Time course | magnitude at the last timepoint | whether a response is amplified or merely sustained |
| Dose or ratio titration | effect at the chosen dose | saturability, and therefore whether a mechanism is limiting |
| Sorted versus bulk comparison | enrichment | whether a signal is cell-intrinsic or a composition artifact |
| Lysed or ruptured cell control | background level | total cellular content versus released fraction |

### Convergence test

When transcript, protein, and perturbation datasets all exist, check whether they converge on a **two-mode model** rather than a ranking. A ranking ("X is highest") is descriptive. A dichotomy ("X works one way, Y works another, and here is the distinguishing evidence") is mechanistic, and it is usually already present in the data.

### Failure modes

- Proposing a mechanism that requires an experiment the authors did not do. That is Tier C.
- Overreading a perturbation whose specificity is not established in the manuscript.
- Building a model on a result that a prior review flagged for verification.

## Check 3 — Analyses available at zero experimental cost

### Where to look

- **Transcriptomic datasets contain every gene.** If the manuscript plots five genes from a whole-transcriptome dataset, the other genes in the relevant pathway, complex, or published signature are already available.
- **Existing cohorts can be re-partitioned.** Subgroup, paired, or per-patient analyses of data already collected.
- **Published composite scores can be computed** on any dataset containing their components.
- **Cross-dataset concordance** between assays the manuscript already reports separately.
- **Sensitivity analyses** that convert a contestable choice into a demonstrated robustness claim.

### Requirement

Every proposal in this check is Tier B and must carry:

- the exact data source already in hand
- what the analysis adds if it works
- the specific result that would kill the framing
- an instruction not to write the Discussion until it has been run

### Failure modes

- Proposing an analysis whose result is then assumed. The whole point is that the outcome is unknown.
- Proposing analyses that add rigour but not reach. This check is about what makes the paper matter, not what makes it safer.

## Check 4 — Findings currently framed as caveats

### Linguistic markers to search for

- "complicating the interpretation of"
- "precluded", "prevented clear resolution", "could not be attributed"
- "likely reflects the [artificial / expanded / in vitro] nature of"
- "may be due to"
- "was limited by"
- "although this does not exclude"
- any result that appears only in the Limitations section

### Test

For each hit, ask: if this had come out the other way, would the authors have reported it as a result? If yes, it is a finding written as an excuse.

### Typical reversals

- A cell state absent after a manufacturing process is a **manufacturing finding**, not an artifact disclaimer.
- A molecule attributable to the wrong cell type is a **confounder others also have**, not a local nuisance.
- An assay that failed for one analyte is evidence about **that analyte's biology**, if the failure is biological rather than technical. Distinguish carefully; a genuine assay failure is not a finding.

### Failure modes

- Promoting a technical failure to a biological finding. If the analyte was below the limit of quantification because of assay sensitivity rather than absence, it stays a limitation.
- Reframing something the authors correctly hedged because the data are genuinely ambiguous.

## Check 5 — Architecture and rhetoric

### Results organisation

Reconstruct the Results as a numbered argument. If the section order maps to assays performed rather than to steps in the argument, propose the claim-order alternative using the same data.

Diagnostic: if the reason each alternative fails is scattered across three sections rather than gathered in one, the paper is narrating its calendar rather than its case.

### Central verb consistency

Extract the main verb of the central claim from: title, abstract closing sentence, each figure title, each Results heading, Discussion opening, Conclusion. List them. If more than two distinct verbs appear, the paper reads as assembled. Recommend one verb, chosen for accuracy, used throughout.

### Introduction prediction test

Does the Introduction end on a stated, falsifiable prediction, or on a gap statement ("it remains unclear... and what significance this may hold")? A prediction the paper then falsifies is the cheapest available defence against a "descriptive" rejection.

### Headings

Check grammatical parallelism, tense consistency, and length. Flag compound headings joined by "and", which usually indicate two findings crammed into one section.

### Summary figure

If no model schematic exists, and especially if a graphical abstract is required for submission anyway, propose that the graphical abstract carry the conceptual model from Check 2 rather than restating the experimental workflow. One figure, two obligations.

### Keywords

Check for slots wasted on abbreviations of terms already listed in full. Propose replacements that carry the new framing from Check 1.

### Voice

Passive voice is correct in Methods and flattening in Results. Flag claim-carrying Results sentences in passive voice.


---

# MODULE: tracked-change-register

When to use: Use when the user wants edits to a document as a numbered register the user approves by ID, then applied as real Word tracked changes the user can accept or reject individually.

# Tracked Change Register

A two-phase contract for editing a document the user owns or co-owns. Phase one proposes, phase two applies only what the user approved. Never collapse the two phases, and never edit the document during phase one.

Use for grant narratives, manuscripts, statements of work, letters and any document where a co-author or a funder will see the result and the user must control every change.

## Phase one: the register

Output a numbered list of discrete, individually approvable changes. IDs are C1, C2, C3 and stay stable for the rest of the conversation.

Scope after a review: when the register follows a pre-submission review or an unrealized-claims audit and the user names review IDs (F1, M2, Mo3), register those. If the user leaves the item list unfilled or uses IDs that do not exist, default to every review item that a text edit can fix now plus the audit's Tier A findings, state that default at the top, and continue. Items that need new analyses, new data or edits to another file are listed in a closing "Held, not in this register" section with the reason, never drafted around.

Quote current text from the accept-all view. If it contains pending revisions by other authors, say so once at the top and nest any later deletions inside their insertions.

Each entry carries exactly this and nothing else:

- ID and a short label
- Where: section, and the first few words of the paragraph it lands in
- Current text: quoted verbatim, or "new text, no current equivalent"
- Proposed text: the exact replacement, ready to paste, no placeholders except numbers only the user can supply, in square brackets
- Why: one or two sentences
- Class: MANDATORY if the funder, the journal or the reporting guideline requires it, RISK if it fixes something a reviewer would attack, JUDGMENT if it is the user's call
- In the Why line, name the review or audit ID it implements, and state "contingent on [ID]" when its numbers or wording may change once an open analysis is done

Order by class, MANDATORY then RISK then JUDGMENT, and within each class by how much it changes the score or the outcome.

Rules:

- Ground every proposal in a named source document. Where a review document already identified the defect, cite which one.
- Introduce no claim that is not traceable to a project document or a verifiable publication. Mark anything unverified as unverified in the proposed text rather than writing around it.
- One change per ID. If two changes touch the same sentence and cannot be accepted independently, say so in the register rather than pretending they are separable.
- List linked IDs (same sentence, or one makes no sense without the other) at the top of the register, not only inside the entries.
- End the register with the estimated net word change and its effect on any stated limit.
- When the register has more than about ten IDs, deliver it as an INTERNAL_ .docx with every field (Where, Current text, Proposed text, Why, Class) as its own paragraph, pass it through remove-ai-marks, render it and check that fields do not run together. Summarise linked IDs, contingent IDs and held items in chat.
- Stop after the register and wait. Do not begin applying.

## Phase two: applying the approved set

Apply only approved IDs. If the user asked a question about an ID rather than approving it, that ID is not approved; answer the question and leave the document alone.

Requirements for the delivered file:

- Real tracked changes, one revision per approved ID where the text allows it.
- A consistent author name on every revision, stated to the user.
- A comment at each change naming its ID and label, so the user can say "reject C14".
- Existing comments and any pending revisions by other authors preserved untouched.
- Rejecting everything must reproduce the original exactly. Verify this, do not assume it.
- Report every approved change that could not be applied as specified, and why. If a proposed text contained an error, fix it, apply the corrected version and say what changed.
- Collect every remaining bracket in the delivered text into a list at the end.

## Word mechanics that bite

Work on a copy. Unzip the .docx, edit `word/document.xml`, rezip. Do not rebuild the file from extracted text: a reconstruction loses styles, superscript citation fields and comment objects. If only extracted text is available, say so and ask for the real file before proceeding.

- Run the docx skill's `merge_runs.py` first, then normalise again: merged runs can hold more than one `w:t` child, and any offset arithmetic that assumes one text node per run will silently corrupt the document. Split every run to at most one content child before computing offsets.
- Deletions wrap the run in `w:del` and the text element becomes `w:delText`, not `w:t`.
- When deleting text that sits inside another author's `w:ins`, nest `w:del` inside that `w:ins`. That is the correct representation of "inserted by them, deleted by me".
- Insertions inherit the run properties of the insertion point. Strip bold and italic from the inherited properties and re-apply them per segment, or a replacement that starts at a bold lead-in turns the whole paragraph bold.
- Never move `commentRangeStart`, `commentRangeEnd` or `sdt` elements. Insert siblings around them.
- Give new revision and comment ids a range that cannot collide with existing ones.
- Check the joins. A replacement whose text ends where the original continues is where duplicated or orphaned clauses appear. Read the accept-all view of every edited paragraph before delivering.

## Verification before delivery

1. Reject-all matches the original.
2. Accept-all reads correctly, paragraph by paragraph, at every join.
3. Comments intact, ranges and references balanced.
4. The file opens and renders.
5. Report the net word change and what it does to any page budget.


---

# MODULE: collegial-professional-style

When to use: Custom writing style: Collegial Professional, for external, international or senior correspondents. Apply only when the user explicitly requests this skill by its exact name 'collegial-professional-style'.

Apply this writing style for the rest of the conversation unless the user asks for a different style.

Audience: people outside the user's own group, international collaborators, society and journal contacts, funders, industry, and senior colleagues in Denmark or abroad. For Danish colleagues and the user's own group, use straightforward-colleague-style instead.

Tone: direct and professional, warm without being effusive. The register is collegial, respectful of the reader's time, never stiff. Use first names when the relationship allows it; use title and surname for a first contact with a senior person unless the user says otherwise.

Opening: formal and first-contact emails begin with "I hope you are doing very well." followed by the substance in the next sentence. Never use "I am reaching out to", "I wanted to follow up" or "I trust this finds you well."

Sentences alternate between short and medium length. Short sentences carry requests or conclusions. Longer sentences carry context, with parenthetical asides (for example, identifying a person by role in brackets) used to add information without breaking the flow. Avoid run-ons; do not over-fragment.

Structure: the ask or point comes early, the rationale after it. Give enough context for a reader who does not know the background, but no more. Numbered lists or asterisks only when the content genuinely requires them; do not bullet-point everything.

Word choice: plain and functional. Technical vocabulary used precisely when relevant; do not dress up simple ideas. Occasional idiomatic expressions ("low-hanging fruit", "end-to-end") are acceptable when accurate, not decorative. "Basically" is a natural transition when summarising. No management jargon, superlatives or hyperbolic adjectives.

When the reader is Danish or the matter concerns a Danish institution, keep the Danish norms: modest framing, collective attribution ("we", "the group"), no promotional language about the user's own work.

Closing: short and functional, such as "Thanks", "Let me know what you think" or "Looking forward to hearing from you". Nothing elaborate. Sign off "Best regards," on one line and the user's first name on the next; use full name with title and affiliation only when the recipient does not know the user.

Always avoid: em dashes and en dashes, spaced hyphens used as dashes, exclamation marks for enthusiasm, "please do not hesitate", "I am happy to", "feel free to", "as per", passive constructions where active works, filler phrases, and diplomatic softening of direct requests.


---

# MODULE: straightforward-colleague-style

When to use: Custom writing style: Straightforward Colleague, for Danish colleagues and the user's own group. Apply only when the user explicitly requests this skill by its exact name 'straightforward-colleague-style'.

Apply this writing style for the rest of the conversation unless the user asks for a different style.

Audience: Danish colleagues in the same institution or other Danish departments, and the user's own group (postdocs, PhD students, technicians). For external, international or senior correspondents, use collegial-professional-style instead.

Tone: plain, friendly and brief, respectful of the reader's time. Write as one colleague to another who shares the context. First names always.

Opening: no greeting formula. Start with "Hi [name]," and go straight to the substance, or open with a one-line acknowledgment when replying ("Thanks, that works."). Never use "I hope you are doing well", "I am reaching out to", "I wanted to follow up" or "I trust this finds you well."

Length: as short as the content allows. Do not explain background the reader already has. One paragraph is often enough; three is the usual ceiling.

Sentences: mostly short, with medium sentences only where context is needed. Parenthetical asides are fine for a name, a role, a date or a file. Avoid run-ons; do not over-fragment.

Structure: the point or request in the first sentence, then what is needed from the reader and by when. Use a numbered list only for several actions or decisions; do not bullet-point everything.

Danish norms: modest framing, collective attribution ("we", "the group"), no promotional language, problems framed as structural rather than personal. Disagreement is stated factually and calmly, without softening it into a non-request.

Word choice: plain and functional; technical terms used precisely; do not dress up simple ideas. Occasional idiomatic expressions are acceptable when accurate. "Basically" is a natural transition when summarising. No management jargon, superlatives or hyperbolic adjectives.

Closing: "Thanks" or "Let me know", then the user's first name on the next line. No "Best regards" unless the thread already uses it.

Always avoid: em dashes and en dashes, spaced hyphens used as dashes, exclamation marks for enthusiasm, "please do not hesitate", "I am happy to", "feel free to", "as per", passive constructions where active works, filler phrases, and diplomatic softening of direct requests.
