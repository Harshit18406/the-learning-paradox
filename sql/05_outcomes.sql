create temp view outcomes as
select arm,count(distinct classroom) classrooms,count(distinct student) students,
 count(*) observed,avg(practice) practice,avg(exam) exam,
 count(high_learning) responses,avg(high_learning) high_share,
 count(*) filter(where prompts>0) reached,count(*) filter(where follow_up) continued,
 sum(prompts) prompts, count(*) filter(where gpa is not null and grader is not null) adjusted_n
from sessions group by arm order by arm;
-- Pair outcomes with perceptions on exactly the same responding rows.
create temp view calibration as
select arm,high_learning,count(*) responses,avg(practice) practice,avg(exam) exam
from sessions where high_learning is not null group by 1,2 order by 1,2;
create temp view timing as
select lesson,actor,count(*) records,count(logged) dated,count(*)-count(logged) undated
from events group by 1,2 order by 1,2;

-- A student's first observed message can occur after the first observed lesson.
-- Compare consecutive scheduled opportunities, including earlier non-prompting rows.
create temp view transitions as
select arm,prior_prompts>0 as prior_match,count(*) as pairs,
 count(*) filter(where prompts>0) as next_match,
 avg((prompts>0)::int) as next_rate
from ordered where lesson=prior_lesson+1 and arm<>'control'
group by 1,2 order by 1,2;

-- A standardised denominator for coverage diagnostics only.
create temp view opportunity as
with roster as (
 select distinct student,arm,classroom from sessions
)
select r.arm,g.lesson,count(*) as seen_students,
 count(s.student) as scored,count(*)-count(s.student) as unobserved,
 count(distinct r.classroom) filter(where s.student is not null) as represented_classes
from roster r cross join generate_series(1,4) g(lesson)
left join sessions s on r.student=s.student and s.lesson=g.lesson
group by 1,2 order by 1,2;

-- Operational stress test for a hypothetical rule that releases students
-- from extra practice. All rates are descriptive and thresholds are illustrative.
create temp view readiness as
select arm,cutoff,count(*) as scored,
 count(*) filter(where practice>=cutoff) as flagged_ready,
 count(*) filter(where practice>=cutoff and exam<0.5) as missed,
 avg((practice>=cutoff and exam<0.5)::int) as missed_per_session,
 avg((exam<0.5)::int) filter(where practice>=cutoff) as missed_per_flag
from sessions cross join (values (0.6),(0.7),(0.8)) as thresholds(cutoff)
group by 1,2 order by 1,2;
