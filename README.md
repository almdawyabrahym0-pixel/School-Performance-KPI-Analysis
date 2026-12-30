<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=24&duration=2600&pause=900&color=E11D48&center=true&vCenter=true&width=760&height=44&lines=School+Performance+%26+KPI+Analysis" alt="School Performance and KPI Analysis" />
</p>

<p align="center">
  Assessment scores across five campuses, twelve subject departments and six assessment types in 2024-2025, built into a KPI dashboard where every card and chart follows the filters.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-121828?style=for-the-badge&logo=python&logoColor=e11d48" alt="Python" />
  <img src="https://img.shields.io/badge/SQL_Server-121828?style=for-the-badge&logo=microsoftsqlserver&logoColor=e11d48" alt="SQL Server" />
  <img src="https://img.shields.io/badge/Excel-121828?style=for-the-badge&logo=microsoftexcel&logoColor=e11d48" alt="Excel" />
  <a href="https://almdawyabrahym0-pixel.github.io/School-Performance-KPI-Analysis/"><img src="https://img.shields.io/badge/Live_dashboard-e11d48?style=for-the-badge&logo=githubpages&logoColor=white" alt="Live dashboard" /></a>
</p>

## The business problem

- **Which campus performs best.** Alex West averages 70.35%, 6th October 70.15%, and Sheikh Zayed sits lowest at 69.43%.
- **Which departments lead and trail.** Arts tops the table at 70.86% and Business follows at 70.32%; Social Studies is lowest at 69.00%.
- **How the cohort is doing overall.** 13,485 assessment records covering 1,800 students and 145 teachers, with an overall average of 69.83%.
- **What the assessment mix looks like.** Assignments, midterms, projects, finals, quizzes and attendance are compared on the same 0-100 score scale.

## Data source, date and licence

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

The full record, including what is and is not in the repository, is in [`docs/DATA_SOURCE.md`](docs/DATA_SOURCE.md).

## Structure and how to run

<p align="center">
  <img src="docs/ARCHITECTURE.svg" alt="School performance architecture: two workbooks with eleven sheets, pandas cleaning notebook, SQL Server view, KPI framework workbook, Excel dashboard and static page" width="100%" />
</p>

Two workbooks are cleaned into one assessment fact with seven dimensions, the SQL view joins them, and the KPI framework workbook defines each card before the dashboard shows it. The campus figure is built from the student's campus, which is the only join that reproduces the published numbers.
`Scripts/school.ipynb` cleans `Data/school_dataset.xlsx` and `Data/Stu-Ref_with_reference.xlsx` in pandas, putting scores on one scale and repairing missing teacher emails and student categories; `Scripts/SQL-View.sql` builds the `V_School` view that joins assessments to students, classes, courses, teachers, departments, campuses and terms; `Documentation/KPI_Framework.xlsx` defines each KPI; `index.html` holds the pre-aggregated data behind the dashboard.

```bash
pip install pandas openpyxl jupyter
jupyter notebook Scripts/school.ipynb
```

The full walkthrough, including the data step and any SQL load, is in [`docs/RUNBOOK.md`](docs/RUNBOOK.md).

## Data quality tests

Run of record: a fresh run on 30 December 2026 against both workbooks, including the joins that produce the published figures.

- **Fact row count** - rows in `fact_student_assessments`: 13,485
- **Duplicate rows** - exact duplicate rows in the fact and dimensions: 0
- **Missing scores** - `score_points` null: 418 rows, excluded from averages rather than imputed
- **Scores above 100** - `score_points` over the 0-100 scale: 60 rows, highest 138.9
- **Score scale** - `max_mark` against `score_points`: max_mark 10 to 100, score_points already 0-100, so max_mark is not the denominator
- **Label consistency** - assessment type and attendance labels: ` quiz ` appears 68 times beside `Quiz`, `present` 89 times beside `Present`
- **Student join** - `learner_id` to `dim_students.student_key`: 0 unmatched
- **Class join** - `section_code` to `dim_classes.class_code`: 0 unmatched
- **Teacher join** - `teacher_ref` to `dim_teachers.teacher_no`: 0 unmatched
- **Campus join** - campus code to `dim_campuses`: 0 unmatched
- **Guardian join** - `dim_students.family_code` to `dim_guardians.household_ref`: 80.3% match; 19.7% of students have no matching guardian row
- **Campus averages** - average score by the student's campus: Alex West 70.35, 6th October 70.15, Nasr City 69.74, Maadi 69.58, Sheikh Zayed 69.43
- **Department averages** - average score by department: Arts 70.86 highest, Social Studies 69.00 lowest
- **Overall average** - mean of `score_points`: 69.83

Every check, with the method and what it does not cover, is in [`docs/DATA_QUALITY_CHECKS.md`](docs/DATA_QUALITY_CHECKS.md).

## Results and limits

`Data/school_dataset.xlsx` is a practice dataset, and its own README sheet says so: a messy multi-table file built for data-modelling exercises, with keys that do not match across tables and values that need cleaning. The fact table holds 13,485 assessment records; 418 carry no score, 60 sit above 100 (the highest at 138.9), and labels are inconsistent, with both "Present" and "present", "Quiz" and " quiz ". `max_mark` runs from 10 to 100 but is not the denominator of `score_points`, which already sits on a 0-100 scale, so the model sets it to 100 and reports scores on that scale without applying the weighting. Student, teacher and guardian names, emails and phone numbers come with the sample file and are not verified as real people. Every figure describes this practice file, and the campus averages (69.43% to 70.35%) sit inside a single point, so they say nothing about any real school.



## Dashboard

<p align="center">
  <a href="https://almdawyabrahym0-pixel.github.io/School-Performance-KPI-Analysis/"><img src="Dashboard/Screens/web_overview.png" alt="School KPI dashboard, live page: average score, records, best campus, campus spread, score by campus and subject" width="100%" /></a>
</p>
<p align="center">
  <img src="Dashboard/Screens/web_detail.png" alt="School KPI dashboard, live page: score by assessment type and exam year, and how far apart the campuses are" width="100%" />
</p>
<p align="center"><sub>Screenshots captured from the live page on 30 December 2026, 2400 px wide.</sub></p>

## Reproducing the results

```bash
pip install pandas openpyxl jupyter
jupyter notebook Scripts/school.ipynb
```

The full walkthrough, including the data step and the SQL Server load, is in
[`docs/RUNBOOK.md`](docs/RUNBOOK.md).

## Documentation

- [`docs/DATA_SOURCE.md`](docs/DATA_SOURCE.md) - where the data comes from, its period, size and licence.
- [`docs/DATA_QUALITY_CHECKS.md`](docs/DATA_QUALITY_CHECKS.md) - every check run against the files, with its result.
- [`docs/RUNBOOK.md`](docs/RUNBOOK.md) - setup, data, pipeline, SQL load and dashboard rebuild.

<p align="center">
  <a href="https://almdawyabrahym0-pixel.github.io/School-Performance-KPI-Analysis/"><img src="Dashboard/Screens/Dashboard_overview.png" alt="School Performance KPI dashboard: average score by campus and by subject" width="100%" /></a>
</p>

- [`docs/DATA_SOURCE.md`](docs/DATA_SOURCE.md) - where the data comes from, its period, size and licence.
- [`docs/DATA_QUALITY_CHECKS.md`](docs/DATA_QUALITY_CHECKS.md) - every check run against the files, with its result.
- [`docs/RUNBOOK.md`](docs/RUNBOOK.md) - setup, data, pipeline, SQL load and dashboard rebuild.
- [`docs/ARCHITECTURE.svg`](docs/ARCHITECTURE.svg) - the pipeline diagram used above.

Run `python scripts/check_repo.py` to re-check the data and the documentation contract; the same script is
ready as a GitHub Actions job in `scripts/ci/checks.yml`.

<p align="center">
  <a href="https://github.com/almdawyabrahym0-pixel/School-Performance-KPI-Analysis"><img src="https://img.shields.io/badge/Repository-121828?style=for-the-badge&logo=github&logoColor=white" alt="Repository" /></a>
  <a href="https://almdawyabrahym0-pixel.github.io/School-Performance-KPI-Analysis/"><img src="https://img.shields.io/badge/Live_dashboard-e11d48?style=for-the-badge&logo=githubpages&logoColor=white" alt="Live dashboard" /></a>
  <a href="https://almdawyabrahym0-pixel.github.io/Portfolio/"><img src="https://img.shields.io/badge/Portfolio-0a0d14?style=for-the-badge&logo=googlechrome&logoColor=e11d48" alt="Portfolio" /></a>
</p>
