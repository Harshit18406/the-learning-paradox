# Release record

| Area | Decision and check |
|---|---|
| Scope | Study an existing classroom experiment. Exclude organic adoption, profit and long-term retention claims. |
| Source | Pin the original commit and two CSV checksums. Preserve the uploaded archive separately. |
| SQL | Enforce one row per student and lesson, aggregate prompts first, compare grade and assignment fields on matches, and retain unmatched score records. |
| Analysis | Follow the paper's covariates. Keep assignment intact. Use classroom-clustered covariance with small-sample correction and 43 reference degrees of freedom. The analysis uses observed complete cases and cannot recover the entire randomised roster. |
| Multiplicity | Six pairwise endpoint tests comprise one case-study family. Report individual intervals and Holm p-values. The original study may use different inference conventions. |
| Robustness | Test equal student weights, unadjusted scores, the authors’ flagged class–lesson omissions, removing lesson two, and four-lesson attendees. The last two change the target population or time window. |
| Product extension | Vary hypothetical practice gates to reveal how many learners could skip review. Thresholds are illustrative. |
| Delivery | PostgreSQL, notebook cells, aggregate exports and static chart executed. Formula caches and report structure checked. Desktop acceptance pending. No external publication. |

## Review sequence

1. Reconstruct the denominator for 354/542 and explain how it differs from 354/985.
2. Explain how joining on student alone would duplicate exams.
3. Reconcile a pointwise interval excluding zero with a Holm p-value above 0.05.
4. Defend the delayed test and explain what it cannot identify about the checkpoint.
