---
name: "tracked-change-register"
description: "Use when the user wants edits to a document as a numbered register the user approves by ID, then applied as real Word tracked changes the user can accept or reject individually."
---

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