# Task 2 - Healthcare Data Visualization

**Meroe Asgharbeigi | Workora Healthcare & Pharmacy Data Analytics**

## Submission
- [Visual clinical report (PDF)](visual_clinical_report.pdf) - the six-page required assignment.
- [Creative healthcare report (PDF)](creative_healthcare_report.pdf) - optional portfolio extension exploring hospital stay, improvement and 30-day readmission by diagnosis.
- [Python notebook](healthcare_visualization.ipynb) and [reproducible script](build_visualizations.py).
- [Cleaned source data from Task 1](../task-01/data/patients_clean.csv).
- Supporting tables: [outcome counts](outcome_counts.csv), [correlation matrix](correlation_matrix.csv), [pairwise sample sizes](correlation_pair_counts.csv), [diagnosis summary](diagnosis_summary.csv).

## Interactive BI reports

- **[Tableau Public — Workora Task 2](https://public.tableau.com/app/profile/meroe.asgharbeigi/viz/WorkoraTask2-HealthcareDataVisualization/WorkoraClinicalInsights)** — public interactive dashboard and three worksheet tabs, including diagnosis-specific age histograms, 100% stacked outcome bars, and a 9 × 9 labeled correlation heatmap with a fixed −1 to +1 color scale.
- **[Power BI — Workora Task 2](https://app.powerbi.com/groups/1dab85b5-c696-42fa-968e-e7c235d246d0/reports/d8bc1eae-d38b-475a-8415-293126b9b08a/7240dbe5e00930032201?experience=power-bi)** — native three-page report in My Workspace. Microsoft sign-in and report access are required; use Tableau Public or the PDF for public submission.

- **[Download native Tableau workbook (.twbx)](bi/Workora_Task_2_Healthcare_Data_Visualization.twbx)** — exported directly from Tableau Public; includes the three worksheets, dashboard, source CSV, and data extract for use in Tableau Desktop (Public Edition or Professional).
- **[Download native Power BI report (.pbix)](bi/Workora_Task_2_Healthcare_Data_Visualization.pbix)** — exported directly from Power BI Service with embedded data; opens in Power BI Desktop.

Both BI reports use aggregate chart data derived from the Task 1 cleaned fictional hospital stays. No patient-level identifiers are published in Tableau.

## Key findings
- Heart failure patients averaged 66.0 years; asthma patients averaged 33.2 years (32.8-year difference).
- Improvement: 69.1% (429/621) in male records and 65.4% (375/573) in female records, a 3.6 percentage-point gap based on unrounded figures.
- Systolic/diastolic blood pressure correlation: r = 0.75. Weight/BMI: r = 0.82 (BMI uses weight in its formula).
- Stroke had the longest median stay (12 days); asthma the shortest (3 days).

## Reproduce

From the repository root, using Python 3.10+:

```bash
pip install -r task-02/requirements.txt
python task-02/build_visualizations.py
```

Open the notebook from the task-02 directory to explore the charts interactively. The script imports the 1,200 cleaned stays from Task 1, verifies unique patient IDs, and leaves the source unchanged. The age histograms use identical 10-year bins and axes. Outcome shares use group-specific denominators; six records with missing sex are disclosed separately. Pearson correlations use pairwise complete data; the matrix has nine variables, including calculated BMI. HbA1c is omitted because it is diabetes-specific.

All records are fictional. The analysis is exploratory and not evidence of clinical effectiveness, causation, significance or quality of care.