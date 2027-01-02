<p align="center">
  <img src="assets/hero.svg" alt="School Performance KPIs: 13,485 assessment records across 1,798 learners, and a score column that needed a decision before it could be charted" width="100%" />
</p>

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&duration=2600&pause=900&color=14B8A6&center=true&vCenter=true&width=780&height=44&lines=School+Performance+%26+KPI+Analysis;13%2C485+assessments+%C2%B7+1%2C798+learners+%C2%B7+5+campuses;The+first+KPI+job+was+deciding+what+the+data+supports" alt="School Performance and KPI Analysis" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-0a0d14?style=for-the-badge&logo=python&logoColor=14b8a6" alt="Python" />
  <img src="https://img.shields.io/badge/SQL_Server-0a0d14?style=for-the-badge&logo=microsoftsqlserver&logoColor=14b8a6" alt="SQL Server" />
  <img src="https://img.shields.io/badge/Power_BI-0a0d14?style=for-the-badge&logo=powerbi&logoColor=14b8a6" alt="Power BI" />
  <img src="https://img.shields.io/badge/Excel-0a0d14?style=for-the-badge&logo=microsoftexcel&logoColor=14b8a6" alt="Excel" />
  <a href="https://almdawyabrahym0-pixel.github.io/School-Performance-KPI-Analysis/"><img src="https://img.shields.io/badge/Live_dashboard-14b8a6?style=for-the-badge&logo=githubpages&logoColor=0a0d14" alt="Live dashboard" /></a>
</p>

A star schema of assessment records across five campuses, twelve departments and six assessment types, cleaned in pandas, joined in SQL Server, and served as a KPI dashboard where every card follows the filters. The interesting part is not the average score. It is that four out of five rows could not be turned into a percentage at all until the scale question was settled.

## Contents

- [The question](#the-question)
- [What the data is](#what-the-data-is)
- [The first job: what the score column can support](#the-first-job-what-the-score-column-can-support)
- [The numbers that survive](#the-numbers-that-survive)
- [How the records break down](#how-the-records-break-down)
- [Where the load sits](#where-the-load-sits)
- [The dashboard](#the-dashboard)
- [Reproduce it](#reproduce-it)
- [What this does not claim](#what-this-does-not-claim)
- [Docs](#docs)

## The question

A school group has five campuses, 210 sections and about 1,800 learners. The dashboard has to answer four things and nothing more:

1. Which campus is ahead, and by how much.
2. Which departments lead and which trail.
3. How the cohort is doing overall.
4. What the assessment mix actually looks like.

Everything below is measured on this file, which is practice data (see [What this does not claim](#what-this-does-not-claim)).

## What the data is

| | |
|---|---|
| Dataset | School assessment records, one workbook with ten sheets |
| Publisher | A practice dataset built for data-modelling exercises; its own `README` sheet says so |
| Link | None recorded |
| Licence | No licence file in the repository |
| Period | Assessment dates 1 January 2024 to 3 July 2025 |
| Fact table | `fact_student_assessments`: 13,485 rows, 9 columns |
| Dimensions | 1,800 students, 145 teachers, 95 courses, 210 classes, 12 departments, 5 campuses, 8 terms, guardians |
| Grain | One row per assessment record |
| Provenance | Practice data. Names, emails and phone numbers ship with the sample file and are not verified as real people |

The fact table carries `score_points`, `max_mark`, `assessment_kind`, `presence_flag`, `grade_txt`, `exam_dt`, and three keys: `learner_id`, `section_code`, `record_id`. Every join key resolves: `learner_id` to students, `section_code` to classes, teacher refs to teachers, campus codes to campuses, all with zero unmatched rows. The guardian join does not: 19.7% of students have no matching guardian row.

## The first job: what the score column can support

`score_points` arrives with a second column, `max_mark`, holding 10, 15, 20, 25, 50 or 100. The obvious move is to divide. That move is wrong, and the chart shows why.

<p align="center">
  <img src="assets/score-integrity.png" alt="Dividing score_points by max_mark gives a 287.2% column mean; treating score_points as a 0-100 scale gives 69.8%" width="100%" />
</p>

9,974 of the 13,067 scored rows sit above their own `max_mark`. A row scoring 47.9 against a paper worth 15 is not a student who beat the paper; it is a column that has already been normalised to 0-100 while `max_mark` still records the original paper weight. Divided, the column averages 287.2%. Read as what it is, it averages 69.8%.

<p align="center">
  <img src="assets/score-distribution.png" alt="Distribution of score_points: mean 69.8, median 71.6, sixty records above 100, highest 138.9" width="100%" />
</p>

So the model sets the denominator to 100 and reports scores on that scale, without applying the paper weighting. The residual damage is small and visible: 418 rows carry no score and are excluded rather than imputed, and 60 rows sit above 100, the highest at 138.9, which no 0-100 scale should produce.

Labels are the second layer of the same problem. A `GROUP BY` on the raw text splits one category into two:

<p align="center">
  <img src="assets/label-problems.png" alt="Five label problems: 561 rows with grade Absent, 388 blank grades, 186 lower-case gender codes, 89 lower-case present flags, 68 quiz labels with a leading space" width="100%" />
</p>

- `grade_txt` uses `Absent` as a grade in 561 rows, next to A, A-, B+, B, C+, C, D and F.
- `grade_txt` is blank in 388 rows.
- `gender_code` mixes `F`/`M` with `female`/`male` in 186 rows.
- `presence_flag` mixes `Present` with `present` in 89 rows.
- `assessment_kind` mixes `Quiz` with ` quiz ` (leading space) in 68 rows.

None of these is fatal. Each one silently mis-counts if it is left alone, which is the whole argument for a cleaning step before a KPI card.

## The numbers that survive

Once the scale is settled, the averages are tight. Campus means, by the student's campus, across the whole period:

| Campus | Mean score | Records |
|---|---:|---:|
| Alex West | 70.35 | 1,888 |
| 6th October | 70.15 | 3,066 |
| Nasr City | 69.74 | 3,242 |
| Maadi | 69.58 | 2,286 |
| Sheikh Zayed | 69.43 | 2,585 |

Departments, same treatment:

| Department | Mean score | Records |
|---|---:|---:|
| Arts | 70.86 | 1,005 |
| Business | 70.33 | 866 |
| PE | 70.17 | 1,090 |
| Mathematics | 70.00 | 1,550 |
| Science | 69.83 | 1,459 |
| IT | 69.73 | 1,838 |
| Humanities | 69.71 | 819 |
| Engineering Basics | 69.61 | 1,121 |
| Music | 69.58 | 728 |
| Languages | 69.50 | 515 |
| Support Services | 69.39 | 1,441 |
| Social Studies | 69.00 | 635 |

The whole spread between the best and worst campus is 0.92 points, and between the best and worst department 1.86 points, on a cohort mean of 69.83. A dashboard can show that honestly. A headline cannot.

## How the records break down

<p align="center">
  <img src="assets/assessment-kinds.png" alt="Assessment records by kind: Assignment 3,720, Quiz 3,208, Midterm 2,205, Project 1,817, Attendance 1,259, Final 1,208, and a quiz label with a leading space at 68" width="100%" />
</p>

Assignments are the largest kind at 3,720 records, then quizzes at 3,208, midterms at 2,205, projects at 1,817, attendance at 1,259 and finals at 1,208. Attendance sits in the same table as the exams, which is why the presence flag has to be read as part of the assessment record rather than as a separate register.

<p align="center">
  <img src="assets/attendance-mix.png" alt="Presence flags: Present 10,396 at 77.1 percent, Late 1,272, Absent 1,091, Excused 637, and a lower-case present at 89" width="100%" />
</p>

77.1% of records are marked Present, 9.4% Late, 8.1% Absent and 4.7% Excused. The fifth bar is the same word in lower case, 89 rows, kept visible on purpose.

## Where the load sits

<p align="center">
  <img src="assets/campus-load.png" alt="Students and teachers by campus: 456 to 254 students, 26 to 34 teachers, so 10 to 13 students per teacher" width="100%" />
</p>

The busiest campus carries 456 students against the smallest at 254, but staffing does not follow: teacher counts run 26 to 34, so the ratio moves between 10 and 13 students per teacher. That is the kind of imbalance a KPI card is supposed to surface, and it is real in this file.

<p align="center">
  <img src="assets/monthly-volume.png" alt="Assessment records by exam month across nineteen months, with July 2025 holding only seventy-five records" width="100%" />
</p>

Eighteen full months of records plus a stub: July 2025 holds 75 rows because the extract stops on 3 July. Any month-over-month card that reads that bar as a collapse is wrong, so the dashboard labels the last period instead of comparing it.

<p align="center">
  <img src="assets/teacher-salaries.png" alt="Distribution of monthly salary across 145 teachers, median 9,377 against a mean of 10,816" width="100%" />
</p>

The staff dimension carries a salary column: median 9,377, mean 10,816, from 2,883 to 34,638 in the file's own currency (unlabelled). The gap between mean and median is a short tail of senior staff, and it is the reason cost-per-student cards use the median.

## The dashboard

<p align="center">
  <a href="https://almdawyabrahym0-pixel.github.io/School-Performance-KPI-Analysis/"><img src="Dashboard/Screens/web_overview.png" alt="Live dashboard: average score, record count, best campus, campus spread, score by campus and by subject" width="100%" /></a>
</p>
<p align="center">
  <img src="Dashboard/Screens/web_detail.png" alt="Live dashboard, detail view: score by assessment type and exam year, and the distance between campuses" width="100%" />
</p>

The page is a single static `index.html` with the aggregates pre-computed, so it loads without a backend. Every card and chart responds to the same campus, department, term and assessment-type filters.

## Reproduce it

```bash
pip install pandas openpyxl jupyter
jupyter notebook Scripts/school.ipynb
```

The notebook cleans `Data/school_dataset.xlsx` in pandas: it settles the score scale, repairs the label casing, and fills missing teacher emails and student categories. `Scripts/SQL-View.sql` builds the `V_School` view that joins the fact to students, classes, courses, teachers, departments, campuses and terms, so the BI layer never touches raw sheets. `Documentation/KPI_Framework.xlsx` defines each card before it is built.

```bash
python scripts/check_repo.py
```

re-checks the data and the documentation contract in one pass.

## What this does not claim

- **Not real students.** This is a practice dataset, built for data-modelling exercises. The names, emails and phone numbers in it are sample values.
- **No causal reading.** Campus and department gaps of under two points on this file are noise, not performance. Nothing here supports a claim that one campus teaches better.
- **No ranking of teachers.** The file links teachers to sections, not to outcomes, and the salary column is unlabelled currency.
- **No forecasting.** Nineteen months, one of them a three-day stub, is not a time series to project from.
- **No licence.** There is no licence file in the repository, so the code is not offered under a grant it does not have.
- **One scale decision.** Scores are read as a 0-100 scale with `max_mark` ignored. If the source system ever meant `max_mark` to apply, every average here changes, and the 287% figure is the evidence for why that reading was rejected rather than an error being hidden.

## Docs

- [`docs/DATA_SOURCE.md`](docs/DATA_SOURCE.md) - where the data comes from, its period, size and licence.
- [`docs/DATA_QUALITY_CHECKS.md`](docs/DATA_QUALITY_CHECKS.md) - every check run against the file, with its result and what it does not cover.
- [`docs/RUNBOOK.md`](docs/RUNBOOK.md) - setup, data, pipeline, SQL load and dashboard rebuild.
- [`docs/ARCHITECTURE.svg`](docs/ARCHITECTURE.svg) - the pipeline diagram.

<p align="center">
  <a href="https://github.com/almdawyabrahym0-pixel/School-Performance-KPI-Analysis"><img src="https://img.shields.io/badge/Repository-0a0d14?style=for-the-badge&logo=github&logoColor=white" alt="Repository" /></a>
  <a href="https://almdawyabrahym0-pixel.github.io/School-Performance-KPI-Analysis/"><img src="https://img.shields.io/badge/Live_dashboard-14b8a6?style=for-the-badge&logo=githubpages&logoColor=0a0d14" alt="Live dashboard" /></a>
  <a href="https://almdawyabrahym0-pixel.github.io/Portfolio/"><img src="https://img.shields.io/badge/Portfolio-0a0d14?style=for-the-badge&logo=googlechrome&logoColor=14b8a6" alt="Portfolio" /></a>
</p>
