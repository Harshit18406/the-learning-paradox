-- Temporary objects only. Use a fresh connection.
create temp table scores (
 student integer, classroom text, grade int, lesson int, grader text,
 practice double precision, exam double precision, perception text,
 gpa double precision, arm text, teacher text, honors int,
 primary key(student,lesson), check(lesson between 1 and 4),
 check(practice between 0 and 1 and exam between 0 and 1)
);
create temp table events (
 event_id integer primary key, student int, lesson int, actor text,
 thread text, problem int, grade int, logged timestamp, arm text
);
