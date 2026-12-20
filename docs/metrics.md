# Measurement contract

The unit is one scored non-honors student in one scheduled lesson unless specified. Raw summaries weight each observed lesson equally. The score population is independent of the chat match. No payment or discovery events are available.

| Measure | Numerator and denominator | Window and caveat |
|---|---|---|
| Independent performance | Sum of exam fractions / scored sessions | Same lesson after help is removed. Primary product outcome |
| Practice performance | Sum of practice fractions / scored sessions | Immediate task completion with assigned resources |
| Prompt coverage | AI sessions with at least one matched student turn / scored AI sessions | Assignment to the AI arm is the opportunity proxy. Missing logs may look like non-use |
| Prompt intensity | Matched user messages / scored AI sessions | Includes observed zeros. No system or assistant messages |
| Follow-up share | Sessions with at least two student turns in one thread / matched sessions | A follow-up can mean productive iteration or confusion |
| Repeat interaction | Consecutive scored lesson pairs with prompts in both / consecutive pairs with prompts in the earlier lesson | Same student, no skipped lesson. One learner can contribute three pairs. Scheduled use differs from organic retention |
| High perceived learning | Top two Q1 categories / recognised answers | Case normalised, both spellings of “a little” counted as low, missing and dash excluded. This is a perception, not a predicted mark |
| Progression risk | Practice at or above cutoff and exam below 50% / all scored sessions | Operational impact of a hypothetical rule. Repeat at 60%, 70%, 80% |
| Risk among flags | Same numerator / sessions above or at cutoff | Selected after treatment. Unsuitable for causal comparisons |
| Four-session coverage | Students seen four times / students ever observed in arm | Measured across scheduled lessons. No inference about unseen students |
| Adjusted effect | 100 × difference in fitted assignment coefficients | Score points, no division by control. Control coefficient is zero by construction |

In [consecutive opportunities](../reports/transitions.csv), 614/640 Tutor and 502/531 Base pairs with a prior prompt also have one in the next lesson. Do not translate these into voluntary return rates. In [perception results](../reports/calibration.csv), Tutor students reporting high learning average 42.1% unaided versus 27.6% among other respondents. Prior skill and selective response can explain the difference.
