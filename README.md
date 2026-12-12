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

<p align="center">
  <a href="https://almdawyabrahym0-pixel.github.io/School-Performance-KPI-Analysis/"><img src="Dashboard/Screens/Dashboard_overview.png" alt="School Performance KPI dashboard: average score by campus and by subject" width="100%" /></a>
</p>

### What it answers

- **Which campus performs best.** Alex West averages 70.35%, 6th October 70.15%, and Sheikh Zayed sits lowest at 69.43%.
- **Which departments lead and trail.** Arts tops the table at 70.86% and Business follows at 70.32%; Social Studies is lowest at 69.00%.
- **How the cohort is doing overall.** 13,485 assessment records covering 1,800 students and 145 teachers, with an overall average of 69.83%.
- **What the assessment mix looks like.** Assignments, midterms, projects, finals, quizzes and attendance are compared on the same 0-100 score scale.

### How it was built

`Scripts/school.ipynb` cleans `Data/school_dataset.xlsx` and `Data/Stu-Ref_with_reference.xlsx` in pandas, putting scores on one scale and repairing missing teacher emails and student categories; `Scripts/SQL-View.sql` builds the `V_School` view that joins assessments to students, classes, courses, teachers, departments, campuses and terms; `Documentation/KPI_Framework.xlsx` defines each KPI; `index.html` holds the pre-aggregated data behind the dashboard.

<p align="center">
  <a href="https://github.com/almdawyabrahym0-pixel/School-Performance-KPI-Analysis"><img src="https://img.shields.io/badge/Repository-121828?style=for-the-badge&logo=github&logoColor=white" alt="Repository" /></a>
  <a href="https://almdawyabrahym0-pixel.github.io/School-Performance-KPI-Analysis/"><img src="https://img.shields.io/badge/Live_dashboard-e11d48?style=for-the-badge&logo=githubpages&logoColor=white" alt="Live dashboard" /></a>
  <a href="https://almdawyabrahym0-pixel.github.io/Portfolio/"><img src="https://img.shields.io/badge/Portfolio-0a0d14?style=for-the-badge&logo=googlechrome&logoColor=e11d48" alt="Portfolio" /></a>
</p>
