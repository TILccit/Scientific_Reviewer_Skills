---
name: manuscript-review-workflow
description: "Default entry point when the user uploads a full oncology or immunotherapy manuscript and says 'do a review of this manuscript', 'review this paper' or similar: runs pre-submission review, unrealized-claims audit and tracked-change register in one pass and delivers the files. Takes precedence over research-desk:paper-critique and over the standalone pre-submission review for any general review request."
---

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