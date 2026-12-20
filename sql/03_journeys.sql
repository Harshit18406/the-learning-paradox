-- Follow-ups are additional user turns within a recorded thread.
create temp view turns as
select *,row_number() over(partition by student,lesson,thread
 order by logged nulls last,event_id) as turn_no
from events where actor='user';

-- Collapse before joining so prolific users cannot reweight scores.
create temp table sessions as
with use_by_session as (
 select student,lesson,grade,arm,count(*) prompts,count(distinct problem) problems,
 count(distinct thread) threads, bool_or(turn_no>1) follow_up
 from turns group by 1,2,3,4
)
select s.*,coalesce(prompts,0) prompts,coalesce(problems,0) problems,
 coalesce(threads,0) threads,coalesce(follow_up,false) follow_up,
 case when lower(trim(perception)) in ('quite a lot','a great deal') then 1
      when lower(trim(perception)) in ('moderately','a little','a litttle','nothing at all') then 0 end high_learning
from scores s left join use_by_session using(student,lesson,grade,arm) where honors=0;

create temp view ordered as
select *,lag(lesson) over w prior_lesson,lag(prompts) over w prior_prompts,
 min(lesson) filter(where prompts>0) over(partition by student) first_prompt_lesson
from sessions window w as (partition by student order by lesson);
