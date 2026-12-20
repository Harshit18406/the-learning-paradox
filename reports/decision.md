# Product decision memo
**For the education product team | Decision requested — authorise a limited guided-tutor pilot**

Keep standard resources as the default. Do not launch unrestricted assistance for independent-learning goals. Test a guided tutor followed by an unaided question before learners progress.

## Why the two scorecards disagree

Practice measures what the student and the tool can accomplish together. The exam measures what the student can do alone shortly afterwards. A guided dialogue can help complete a problem without teaching a transferable method. The available scores cannot identify the mechanism.

| Comparison in score points | Practice | Independent exam | Individual exam 95% interval | Exam p, Holm |
|---|---:|---:|---:|---:|
| Base minus control | +13.70 | −5.43 | [−9.96, −0.91] | .059 |
| Tutor minus control | +36.13 | −0.43 | [−3.13, +2.27] | .749 |
| Tutor minus Base | +22.43 | +5.00 | [+0.30, +9.70] | .075 |

All three practice differences survive correction. The guided tutor looks more promising than Base on the exam, but a direct test after Holm correction remains inconclusive. The pointwise intervals use one comparison at a time. [All estimates](effects.csv)

## Product priorities

1. **Require an independent checkpoint.** Under an illustrative 70% practice threshold, 354 of 985 Tutor sessions would advance despite scoring below half unaided. That is 35.9% of all scored Tutor sessions and 65.3% of those flagged ready. A checkpoint could catch misunderstandings. Measure the delayed score, added minutes and unnecessary review assignments. Different test difficulty may explain part of the mismatch. Teachers should calibrate the rule against curriculum goals.
2. **Measure learning before optimising engagement.** Tutor sessions averaged 20.45 student prompts versus 9.57 for Base. The share with a matched prompt was similar at 95.4% and 94.9%. The difference is mainly depth. Guided questions can create extra turns by design. Raising usage targets could increase costs without improving transfer.
3. **Improve observation coverage.** The study captured all four lessons for 49.1% of seen control students and 65.0% of seen Tutor students. Only 14 of 17 control classes appear in lesson two. Excluding that lesson in every arm shifts Tutor versus control to +1.07 points [−1.81, +3.95]. Collect scheduled rosters and absence reasons before scaling. [Coverage](opportunity.csv)

## What leadership can and cannot infer

The experiment estimates the effect of offering a classroom experience under study conditions. Results rely on comparability of observed outcomes despite uneven attendance and missing covariates. The study cannot establish sustained learning, a causal effect per prompt, paid conversion or profit. Even at the central scenario of about $3,022 for 10,000 sessions, a positive return requires an agreed value for educational improvement. [Next test](../docs/pilot.md)
