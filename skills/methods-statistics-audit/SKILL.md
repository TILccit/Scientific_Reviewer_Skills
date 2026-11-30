---
name: methods-statistics-audit
description: Audit design, estimands, endpoints, bias, missingness, survival analysis, multiplicity, and model validity in biomedical manuscripts.
---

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
