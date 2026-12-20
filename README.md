# The Learning Paradox
### Can an AI tutor improve independent maths performance?

**Recommendation — pilot the guided tutor with an unaided checkpoint.** Students assigned the guided tutor scored substantially higher during practice. The experiment leaves open whether they learned more once the tool was removed. A school that unlocks new material on practice scores alone could move students forward too early.

[Decision memo](reports/decision.md) · [Executed analysis](notebooks/01_experiment.ipynb) · [SQL](sql/) · [Power BI project](dashboard/) · [Pilot planner](excel/pilot_planner.xlsx)

![Adjusted effects and prompts per observed lesson](dashboard/preview.png)

## What changes the decision?

| Adjusted difference vs control | Standard assistant | Guided tutor |
|---|---:|---:|
| Practice score | +13.70 pp | +36.13 pp |
| Independent exam score | −5.43 pp | −0.43 pp |
| Individual 95% interval for the exam | −9.96 to −0.91 | −3.13 to +2.27 |
| Exam p-value after Holm correction | 0.059 | 0.749 |

The **standard assistant carries a downside risk**. Its unadjusted-for-multiplicity exam test gives p = 0.020. After accounting for six comparisons, none of the exam contrasts clears 5%. The guided tutor's exam interval still includes a loss of more than three points. A claim of safety or superiority would require more evidence.

**A progression rule can make the wrong decision even when usage is high.** In 542 guided sessions, practice scores reached 70%. In 354 of those, the independent score was below 50%. Raising the practice threshold to 80% still leaves 318 of 477 such sessions. These are hypothetical thresholds applied to observed scores. The comparison does not establish why a student struggled.

## Evidence and scope

This is a secondary analysis of the [Bastani et al. classroom experiment](https://github.com/obastani/GenAICanHarmLearning). The authors assigned classrooms to standard resources, GPT Base or GPT Tutor. Students completed practice and then a same-session exam without assistance. Four scheduled lessons offer limited evidence about voluntary adoption or lasting retention.

- **943 students** contributed 3,255 student–lesson observations. Following the study's main specification, excluding honors classes leaves **839 students across 44 classrooms**.
- **64,486 message records** were checked against outcomes. Student turns were aggregated before joining to avoid overweighting frequent users.
- **825 students and 2,848 observations** enter the adjusted models. Classroom-clustered intervals account for dependence within classes.
- The assignment, outcomes and main regression specification come from the researchers. This case study adds the progression-rule analysis, interaction and coverage diagnostics, six-comparison correction, sensitivity checks and pilot economics.

## Explore the work

| Question | Artifact |
|---|---|
| What do the rows mean and what was excluded? | [Data and quality report](data/README.md) |
| How were prompts linked and consecutive lessons identified? | [Journey construction](sql/03_journeys.sql) and [experience metrics](sql/04_experience.sql) |
| Which practice thresholds would miss struggling learners? | [SQL](sql/05_outcomes.sql) and [sensitivity table](reports/readiness.csv) |
| Which findings survive alternative specifications? | [Experiment notebook](notebooks/01_experiment.ipynb) and [estimates](reports/sensitivity.csv) |
| What would justify a pilot? | [Proposal](docs/pilot.md) and [Excel scenarios](excel/pilot_planner.xlsx) |
| How do the measures work? | [Metric dictionary](docs/metrics.md) and [Power BI guide](dashboard/README.md) |

## Reproduce the analysis

Use Python 3.12 and Node.js 24 with npm. From the repository root, keep the [original ZIP at the analysed commit](https://github.com/obastani/GenAICanHarmLearning/archive/2f63dae1a01d51453826fe07ef5cf6678e339588.zip) outside this repository. Replace the last argument with its local path.

```bash
python -m venv .venv
# Choose the activation command for your shell
.\.venv\Scripts\Activate.ps1
# On macOS or Linux use source .venv/bin/activate instead
python -m pip install -r requirements.txt
npm ci
python scripts/build.py ../GenAICanHarmLearning-main.zip
```

The runner reads two CSVs without extracting the archive. It uses PGlite, an embedded PostgreSQL engine, with temporary tables in one connection. No database credentials are needed. The numbered SQL files also use standard PostgreSQL syntax. For a server run, load the two prepared CSVs after 01 in column order with CSV headers, then run 02–05 in the same session. The tested runtime was PGlite 0.6.3.

The build executes Python cells from [analysis.py](scripts/analysis.py), saves notebook outputs, recreates the figure, Excel model and Power BI sources, then checks the results. Edit that script to change the notebook calculations. Run in a fresh checkout to preserve manual edits. The narrative and example assumptions are specific to the pinned release. Review them manually for any new dataset.

**Privacy.** The local work directory contains student-level data. Keep it private and remove it after use. Only aggregate outputs are included here. Upstream data and code remain subject to their authors' terms.

## Attribution

Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö., and Mariman, R. (2025). [Generative AI without guardrails can harm learning: Evidence from high school mathematics](https://hamsabastani.github.io/education_llm.pdf). PNAS. [Source snapshot](https://github.com/obastani/GenAICanHarmLearning/tree/2f63dae1a01d51453826fe07ef5cf6678e339588) · [Build and decisions](docs/decisions.md).
