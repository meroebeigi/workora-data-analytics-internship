# Workora internship | Healthcare & Pharmacy Data Analytics

Portfolio of reproducible internship assignments by **Meroe Asgharbeigi**.

## Task 1 — Healthcare Data Cleaning & Understanding

Completed using Workora's supplied fictional hospital-stay dataset (1,220 rows, 23 source columns). The workflow retains one record per patient ID, corrects only deterministically recoverable fields, and flags unavailable or implausible values instead of inventing clinical data.

| Deliverable | Link |
|---|---|
| Clean dataset | [patients_clean.csv](task-01/data/patients_clean.csv) |
| Reproducible Python script | [clean_data.py](task-01/clean_data.py) |
| Cleaning log (PDF) | [cleaning_log.pdf](task-01/reports/cleaning_log.pdf) |
| Cleaning log (Markdown) | [cleaning_log.md](task-01/reports/cleaning_log.md) |
| Initial and final audit | [audit.json](task-01/reports/audit.json) |
| Complete action counts | [cleaning_actions.csv](task-01/reports/cleaning_actions.csv) |
| Duplicate record audit | [removed_rows.csv](task-01/reports/removed_rows.csv) |
| Numerical statistics | [numerical_summary.csv](task-01/reports/numerical_summary.csv) |
| Categorical statistics | [categorical_summary.csv](task-01/reports/categorical_summary.csv) |

### Reproduce the analysis

Requires Python 3.10+ only; no external libraries for cleaning.

```bash
python task-01/clean_data.py
```

Optional: regenerate the PDF using `pip install reportlab` followed by `python task-01/report_log.py`.

The source is read as text; the script never edits it. The generated clean data and reports are overwritten deterministically. Assertions enforce the expected row count, unique IDs, range checks, date logic and blood-pressure ordering.

### Key results

* 1,220 source rows → 1,200 unique stays; 14 exact copies and 6 conflicting duplicate rows removed.
* Mean age: 56.35 years. Most common diagnosis: Type 2 Diabetes (203 stays, 16.92%).
* Hospital stay range: 1–28 days; mean 7.85 days.

Source: [Workora Task 1 kit](https://workora.in/kits/healthcare-pharmacy-data-analytics/workora-healthcare-pharmacy-data-analytics-task-1.zip). All patient records are fictional practice data. The numerical ranges and medicine amounts are simplified exercise rules, not clinical or prescribing guidance.
