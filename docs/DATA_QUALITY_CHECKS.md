# Data quality checks

**Run of record:** a fresh run on 30 December 2026 against both workbooks, including the joins that produce the published figures.

**Method:** pandas read of every sheet, then duplicate, missing, range, label-consistency and join checks.

| # | Check | What it tests | Result |
|---:|---|---|---|
| 1 | Fact row count | rows in `fact_student_assessments` | 13,485 |
| 2 | Duplicate rows | exact duplicate rows in the fact and dimensions | 0 |
| 3 | Missing scores | `score_points` null | 418 rows, excluded from averages rather than imputed |
| 4 | Scores above 100 | `score_points` over the 0-100 scale | 60 rows, highest 138.9 |
| 5 | Score scale | `max_mark` against `score_points` | max_mark 10 to 100, score_points already 0-100, so max_mark is not the denominator |
| 6 | Label consistency | assessment type and attendance labels | ` quiz ` appears 68 times beside `Quiz`, `present` 89 times beside `Present` |
| 7 | Student join | `learner_id` to `dim_students.student_key` | 0 unmatched |
| 8 | Class join | `section_code` to `dim_classes.class_code` | 0 unmatched |
| 9 | Teacher join | `teacher_ref` to `dim_teachers.teacher_no` | 0 unmatched |
| 10 | Campus join | campus code to `dim_campuses` | 0 unmatched |
| 11 | Guardian join | `dim_students.family_code` to `dim_guardians.household_ref` | 80.3% match; 19.7% of students have no matching guardian row |
| 12 | Campus averages | average score by the student's campus | Alex West 70.35, 6th October 70.15, Nasr City 69.74, Maadi 69.58, Sheikh Zayed 69.43 |
| 13 | Department averages | average score by department | Arts 70.86 highest, Social Studies 69.00 lowest |
| 14 | Overall average | mean of `score_points` | 69.83 |

## What these checks mean

The joins are checked because the campus average depends on which campus the row is attached to: joining through the teacher gives different numbers (Nasr City 70.08, Alex West 70.05) from joining through the student (Alex West 70.35, Nasr City 69.74). The page uses the student's campus, and this log records both so the choice is visible.

## What is not checked

- No external source, so no reconciliation is possible.
- The 60 scores above 100 are reported but not corrected, because the correct value is unknown.
- Guardian coverage is 80.3%; anything parent-level would rest on the incomplete join.
