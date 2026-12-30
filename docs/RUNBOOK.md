# Runbook: from nothing to the dashboard

Every command below is written to run from a fresh clone on Windows, macOS or Linux. Where a step
needs the full dataset, it says so.

## 1. Prerequisites

- Python 3.10 or newer with pandas, openpyxl and jupyter.
- Microsoft SQL Server only for the view.

## 2. Get the code

```bash
git clone https://github.com/almdawyabrahym0-pixel/School-Performance-KPI-Analysis.git
cd School-Performance-KPI-Analysis
```

## 3. Python environment

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
```

## 4. Install dependencies

```bash
pip install pandas openpyxl jupyter
```

## 5. Get the data

Nothing to download: both workbooks ship in `Data/`.

## 6. Run the pipeline

```bash
jupyter notebook Scripts/school.ipynb      # cleans both workbooks and prepares the model
# the dashboard page reads pre-aggregated values in index.html
```

## 7. Load the model (SQL Server, optional)

Create a database, import the cleaned tables, then run `Scripts/SQL-View.sql` to create the `V_School` view.

## 8. Rebuild the dashboard page

```bash
No build step: `index.html` holds the pre-aggregated data behind the dashboard.
```

## 9. Open it

- Static page: open `index.html`, or the [published version](https://almdawyabrahym0-pixel.github.io/School-Performance-KPI-Analysis/).
- KPI definitions: open `Documentation/KPI_Framework.xlsx`.

## Troubleshooting

- **Campus averages do not match the page.** Check which campus you joined through: teacher campus and student campus give different numbers.
- **Scores look weighted.** They are not: `max_mark` is not the denominator, so the model sets it to 100.
