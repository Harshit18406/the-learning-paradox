# Input dictionary and quality audit

The two upstream files are identified by SHA-256 in [source.json](../reports/source.json). Use the original ZIP, without renaming its internal folders. No chat text is selected for analysis.

| Source field | Prepared field | Interpretation |
|---|---|---|
| Student ID, Class, Year, Session | student, classroom, grade, lesson | Participant key, assignment cluster, school grade and scheduled lesson 1–4 |
| Grader, teacher, gpa_prev | grader, teacher, gpa | Grading category, teacher category and prior GPA fraction |
| Part2Tot, Part3Tot | practice, exam | Normalised scores from 0 to 1 |
| Survey Q1 | perception | Reported amount learned |
| Treatment arm, Honors | arm, honors | control, vanilla (Base), augmented (Tutor) and honors indicator |
| Unnamed index, username, session_id | event_id, student, lesson | Source row index, student key and lesson in timestamped chat file |
| conversation_id, problem_id, grade | thread, problem, grade | Recorded conversation, exercise and school grade |
| role, time_stamp, treatment | actor, logged, arm | user, assistant or system, local time of unspecified zone, and arm with aug mapped to augmented |

## Reconciliation

| Stage | Observations | Students | Classes |
|---|---:|---:|---:|
| All score records | 3,255 | 943 | 50 |
| Main population | 2,899 | 839 | 44 |
| Complete adjusted records | 2,848 | 825 | 44 |

The study's main R script excludes 356 honors rows from six selected classes. Retain all remaining assignment groups regardless of prompt activity. Fifty rows lack prior GPA and one lacks grader. The raw comparison keeps those 51 observations. Both score fields are complete and bounded. Student and lesson form a unique pair. No student changes class and no classroom crosses arms.

Of 64,486 messages in 7,089 threads, 28,666 came from students, 28,731 from assistants and 7,089 from the system. There are 1,167 unmatched messages including 508 student turns across 36 unmatched student–lesson pairs. No matched record conflicts on grade or treatment. The main analysis links 28,158 prompts. Do not assign unmatched messages to a different lesson or infer their scores.

There are 9,949 missing timestamps. All 2,231 missing student timestamps occur in lesson two. Keep those prompts for counts. Within-thread ordering only detects whether a second turn exists. Row index breaks ties and cannot recover elapsed time. Latency and time to value are excluded. Duplicate message text is not a deletion criterion. Unique row indices cannot rule out logging retries.

A missing score opportunity means no row was observed for that student and lesson. This could reflect attendance, testing or recording. The roster uses students seen at least once. It cannot capture completely unseen pupils. A 1:1:1 ratio test on session counts would assume an unsupported allocation and ignore cluster sizes. Verify allocation probabilities and the complete roster before testing mismatch.

[SQL audit](../reports/audit.csv) · [Missing times](../reports/timing.csv) · [Coverage](../reports/coverage.csv)
