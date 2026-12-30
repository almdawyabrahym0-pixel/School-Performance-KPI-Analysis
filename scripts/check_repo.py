#!/usr/bin/env python3
"""Repository checks: fail loudly when the data or the documentation drifts."""
import csv, hashlib, json, os, re, sys

FAILS = []
def check(name, condition, detail=""):
    if condition:
        print(f"ok   {name}")
    else:
        FAILS.append(f"{name}: {detail}")
        print(f"FAIL {name}: {detail}")

def rows(path):
    with open(path, newline="", encoding="utf-8", errors="replace") as f:
        return list(csv.DictReader(f))

def header(path):
    with open(path, newline="", encoding="utf-8", errors="replace") as f:
        return next(csv.reader(f))


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def p(*a): return os.path.join(ROOT, *a)

try:
    from openpyxl import load_workbook
except ImportError:
    print("openpyxl is required: pip install openpyxl")
    sys.exit(2)

wb = load_workbook(p("Data", "school_dataset.xlsx"), read_only=True, data_only=True)
check("ten sheets", len(wb.sheetnames) == 10, str(len(wb.sheetnames)))
fact = list(wb["fact_student_assessments"].iter_rows(values_only=True))
head = fact[0]; body = fact[1:]
check("13,485 assessment rows", len(body) == 13485, str(len(body)))
idx = head.index("score_points")
scores = [r[idx] for r in body]
check("418 missing scores", sum(1 for s in scores if s is None) == 418)
check("60 scores above 100", sum(1 for s in scores if isinstance(s, (int, float)) and s > 100) == 60)
vals = [s for s in scores if isinstance(s, (int, float))]
check("average score 69.83", round(sum(vals) / len(vals), 2) == 69.83, str(round(sum(vals) / len(vals), 2)))
check("1,800 students", len(list(wb["dim_students"].iter_rows(values_only=True))) - 1 == 1800)
for doc in ("docs/DATA_SOURCE.md", "docs/DATA_QUALITY_CHECKS.md", "docs/RUNBOOK.md", "docs/ARCHITECTURE.svg"):
    check(f"doc {doc}", os.path.exists(p(doc)))
sys.exit(1 if FAILS else 0)
