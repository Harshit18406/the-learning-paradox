# Report guide

Open **Tutor.pbip** from the extracted folder using Power BI Desktop with project and enhanced report format support. Keep the Report and SemanticModel folders beside it. Choose Refresh to materialise the embedded aggregate Power Query tables, then save a local copy. No student-level data, file paths or credentials are required.

| Page | Use | Manual acceptance check |
|---|---|---|
| Assignment effects | Select exam or practice. Read the table alongside the chart | Tutor minus control, exam = −0.43 points, low −3.13, high 2.27 |
| Lesson experience | Filter the raw scores and interaction measures by arm | Tutor S1 has 257 sessions and 3,546 / 257 = 13.80 prompts per session. Control prompt measures should be blank |
| Progression risk | Compare hypothetical practice thresholds | Tutor at 70% has 354 below half out of 542 flags, or 65.3% |

The three tables intentionally have separate grains and no relationships. Ratios divide sums in the active filter context. Effect estimates are computed in Python and displayed only for a single contrast and outcome. Readiness totals across multiple thresholds are suppressed because they count the same sessions repeatedly. Measures are in [model.bim](Tutor.SemanticModel/model.bim). Rebuild after updating source data to refresh the embedded snapshot.

The [preview](preview.png) was generated in Python. It is a separate figure. The PBIP, PBIR, PBISM and report JSON descriptors were schema-checked and the field references and embedded aggregates were checked against the output files. Native rendering, DAX, Power Query refresh and visual interactions require Power BI Desktop verification.
