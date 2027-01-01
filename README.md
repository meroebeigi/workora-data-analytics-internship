# Workora Data Analytics Internship

**Healthcare & Pharmacy Data Analytics | Meroe Asgharbeigi**

This repository is my project portfolio for the Workora virtual Data Analytics internship, specializing in healthcare and pharmacy analytics. It documents practical assignments in data preparation, exploratory analysis, statistical reporting and business intelligence, with reproducible code and interactive dashboards.

## Skills and tools

- **Python and Jupyter:** data cleaning, validation, exploratory analysis, descriptive statistics and reproducible workflows.
- **Tableau and Microsoft Power BI:** interactive clinical dashboards and visual storytelling.
- **Data quality and reporting:** missing-value handling, duplicate auditing, clinical range checks, CSV datasets, and PDF reports.

All healthcare records used in the completed projects are fictional practice data supplied by Workora. Each assignment separates the required submission from optional creative portfolio extensions.

## Assignments

| Task | Project | Deliverables |
|---|---|---|
| 1 | [Healthcare Data Cleaning & Understanding](task-01/) | Clean CSV, cleaning log, Python and optional Power BI |
| 2 | [Healthcare Data Visualization](task-02/) | Clinical PDF, creative PDF, Tableau, Power BI and Python |

## Task 1 — Healthcare Data Cleaning & Understanding

Completed using Workora's supplied fictional hospital-stay dataset (1,220 rows, 23 source columns). The workflow retains one record per patient ID, corrects only deterministically recoverable fields, and flags unavailable or implausible values instead of inventing clinical data.

### Required submission — simple report

Use the original cleaning log and required deliverables for the Workora assessment. They have not been modified by the optional portfolio extension.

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


### Optional creative portfolio — separate from the required submission

![Workora Task 1 visual overview](task-01/visuals/portfolio_overview.svg)

| Creative deliverable | Link |
|---|---|
| Three-page visual portfolio report | [creative_portfolio_report.pdf](task-01/visuals/creative_portfolio_report.pdf) |
| Standalone interactive dashboard | [docs/index.html](docs/index.html) (download and open in a browser) |
| Matched-cohort quality impact | [impact.json](task-01/visuals/impact.json) |
| Exploratory summary | [summary.json](task-01/visuals/summary.json) |

The creative report compares **the same retained records** before and after cleaning, including 24 range-rule events across six fields reduced to zero by documented rules. It explores diagnosis mix, stay distribution, monthly admissions, site-level outcomes and readmission rates with known denominators. These are descriptive patterns from fictional data, not evidence of clinical effectiveness or causal relationships.

Regenerate optional artifacts after the cleaning pipeline:

```bash
python task-01/build_visuals.py
pip install reportlab
python task-01/build_creative_report.py
```

### Native Power BI report — separate portfolio extension

| Deliverable | Link |
|---|---|
| Power BI report (.pbix) | [Workora_Healthcare_Analytics.pbix](task-01/power-bi/Workora_Healthcare_Analytics.pbix) |
| Report documentation | [Power BI README](task-01/power-bi/README.md) |

Built in Power BI Service with three interactive report pages: Patient overview, Data quality, and Hospital activity. Includes the imported fictional-data model, transformation steps, before/after audit metrics and a teal-and-amber visual theme. Download the PBIX and open it in Power BI Desktop. This is separate from the required Workora submission and creative report.


## Task 2 — Healthcare Data Visualization

Visual analysis of the 1,200 cleaned fictional hospital stays from Task 1. The required charts compare age across eight diagnoses, treatment outcome percentages by recorded sex, and Pearson correlations among nine numeric clinical measures.

| Deliverable | Link |
|---|---|
| Task 2 project overview | [Task 2 folder](task-02/) |
| Required clinical PDF | [Visual clinical report](task-02/reports/visual_clinical_report.pdf) |
| Optional creative PDF | [Creative healthcare report](task-02/reports/creative_healthcare_report.pdf) |
| Tableau Public dashboard | [Open interactive dashboard](https://public.tableau.com/app/profile/meroe.asgharbeigi/viz/WorkoraTask2-HealthcareDataVisualization/WorkoraClinicalInsights) |
| Tableau native workbook | [Tableau folder](task-02/tableau/) |
| Power BI native report | [Power BI folder](task-02/power-bi/) |
| Python analysis and notebook | [Analysis folder](task-02/analysis/) |
| Supporting statistical tables | [Data folder](task-02/data/) |

See the [Task 2 README](task-02/README.md) for reproduction instructions, findings, denominators and limitations. The Power BI Service report requires sign-in; the public Tableau dashboard and PDF are appropriate for Workora submission.
