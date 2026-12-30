# Data source

Everything the dashboard reports starts here. This page records where the data came from, what
period it covers, how much of it there is, and what the licence allows.

| | |
|---|---|
| Dataset | School assessment records, two workbooks with 11 sheets |
| Publisher | A practice dataset built for data-modelling exercises; its own README sheet says so |
| Link | None recorded |
| Licence | No licence file in the repository |
| Period | Assessment dates from 1 January 2024 to 3 July 2025 |
| Size | 13,485 assessment rows, 1,800 students, 145 teachers, 5 campuses, 12 departments |
| Grain | One row per assessment record in the fact sheet; one row per student, teacher, course, class and campus in the dimensions |
| Provenance status | Recorded as practice data. Names, emails and phone numbers come with the sample file and are not verified as real people |

**Sheets:** `fact_student_assessments` plus `dim_students`, `dim_teachers`, `dim_courses`, `dim_classes`, `dim_departments`, `dim_campuses`, `dim_terms`, `dim_guardians`, a duplicate student and guardian sheet in the reference workbook, and a README sheet.

## What is in this repository

Both workbooks, the cleaning notebook, the SQL view, the KPI framework workbook and the static page.

## What is not in this repository

Nothing: both workbooks are small enough to live in the repository.

## Known limits of the source

- The file is a practice dataset with deliberately messy values; every figure describes this file only.
- 418 records carry no score and 60 sit above 100 (the highest is 138.9), so scores are reported on a 0-100 scale without weighting.
- `max_mark` runs from 10 to 100 but is not the denominator of `score_points`, so it is set to 100 in the model.
- Campus averages sit inside a single point of each other, so they say nothing about any real school.

*Source page checked 30 December 2026. If a line above says the source is not recorded, that is the honest
state of the repository: it is not a gap to fill with a guess.*
