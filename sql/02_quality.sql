create index on events(student,lesson);
analyze events;
create temp view audit as
select count(*) as messages,
 count(*) filter(where actor='user') prompts,
 count(*) filter(where logged is null) missing_time,
 count(*) filter(where actor='user' and logged is null) undated_prompts,
 count(*) filter(where s.student is null) unmatched_messages,
 count(*) filter(where s.student is null and actor='user') orphan_prompts,
 count(*) filter(where s.arm<>e.arm or s.grade<>e.grade) conflicts,
 count(distinct (e.student,e.lesson)) filter(where s.student is null and actor='user') orphan_keys,
 count(distinct e.student) filter(where actor='user') prompting_accounts,
 count(distinct thread) threads,
 (select count(*) from (select classroom from scores group by classroom having count(distinct arm)>1) c) mixed_classes,
 (select count(*) from (select student from scores group by student having count(distinct classroom)>1) c) movers,
 (select count(*) from scores where honors=1) honors_rows,
 (select count(*) from scores where honors=0 and gpa is null) missing_gpa,
 (select count(*) from scores where honors=0 and grader is null) missing_grader
from events e left join scores s using(student,lesson);
