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
