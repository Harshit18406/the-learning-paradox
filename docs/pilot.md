# Proposed experiment and investment gate

**Hypothesis.** A guided tutor bundled with an independent checkpoint improves transfer to unfamiliar questions after two weeks. This design tests the package. A third tutor-only arm would be needed to isolate the checkpoint.

Recruit eligible classes before assignment, record consent and the full roster, then randomise classes 1:1 within school and grade. Use equivalent lesson time and comparable resources. Control uses standard materials. Treatment receives guided help followed by an unaided checkpoint and review if needed. Prevent cross-arm access and record contamination. Have blinded graders mark a common new assessment 14 days after the final lesson.

Declare one primary endpoint, the delayed score on a 0–100 scale. Analyse by assignment with class-clustered inference and pre-specified baseline and stratification variables. Track completion by arm, extra lesson time, unsafe responses, actual cost and teacher workload. Count all assigned students in the flow report. Investigate missing scores with documented reasons and sensitivity bounds. No unplanned interim decisions based on significance.

## Planning assumptions

The observed control exam mean was 32.14%. A delayed test has no observed baseline here. For planning use SD 25 points, minimum detectable difference 4 points, 5% two-sided alpha, 80% power, class size 20, intraclass correlation 0.05 and 10% missing outcomes.

1. Independent sample per arm equals the ceiling of 2 × [(1.96 + 0.842) × 25 / 4]², approximately 614 using unrounded quantiles.
2. Inflate by 1 + 19 × 0.05 = 1.95. Divide by 18 expected observed students per class and round up.
3. The result is **67 classrooms per arm, or 2,680 recruited students**. This exceeds the original main sample. Confirm feasibility, classroom losses and variance with a pilot and cluster simulation. A smaller feasibility study can test the workflow but will have lower power.

Illustrative schedule with parallel classrooms after recruitment is four weekly lessons, two weeks of follow-up and one week to score and audit. Actual recruitment duration is unknown.

## Decision rule

Propose expansion only if the estimate reaches +4 points, the two-sided 95% lower bound exceeds zero, no serious safety issue remains and the team accepts cost and workload. Agree guardrail limits with teachers before recruitment. This rule is stricter than testing against zero, so 80% power for that test does not mean an 80% launch probability. For inconclusive evidence, retain the default and review implementation.

The [workbook](../excel/pilot_planner.xlsx) uses independent cost and sample-size scenarios. At 10,000 sessions and the observed Tutor intensity, the central assumption of $0.005 per turn plus $2,000 fixed requires about $0.302 of benefit per session to break even versus no incremental AI spend. Replace assumptions with actual contracts, staffing costs and usage before budgeting.
