create temp view experience as
select arm,lesson,count(*) observed,count(*) filter(where prompts>0) reached,
 count(*) filter(where follow_up) continued,
 count(*) filter(where first_prompt_lesson=lesson) first_seen,
 sum(prompts) prompts,percentile_cont(0.5) within group(order by prompts) filter(where prompts>0) median_if_active,
 count(*) filter(where prior_lesson=lesson-1 and prior_prompts>0) repeat_eligible,
 count(*) filter(where prior_lesson=lesson-1 and prior_prompts>0 and prompts>0) repeated,
 avg(practice) practice,avg(exam) exam,count(high_learning) responses,avg(high_learning) high_share
from ordered group by arm,lesson order by arm,lesson;

create temp view coverage as
with people as (
 select arm,student,count(*) appearances,sum(prompts) prompts,count(*) filter(where prompts>0) active,
 avg(gpa) gpa from sessions group by arm,student
)
select arm,count(*) students, count(gpa) known_gpa,avg(gpa) baseline,
 count(*) filter(where appearances=4) complete_four,
 count(*) filter(where active>0) ever_matched,
 count(*) filter(where appearances>=2) multiple_observed,
 count(*) filter(where active>=2) multiple_active
from people group by arm order by arm;
