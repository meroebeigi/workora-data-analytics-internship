# Task 2 — Healthcare Data Visualization

**Meroe Asgharbeigi | Workora Healthcare & Pharmacy Data Analytics**

The analysis uses 1,200 cleaned fictional hospital stays from [Task 1](../task-01/data/patients_clean.csv) to explore age distribution by diagnosis, treatment outcomes by recorded sex and relationships among clinical variables.

## Required submission

| Deliverable | Link |
|---|---|
| Visual clinical report (6-page PDF) | [Open report](reports/visual_clinical_report.pdf) |
| Tableau Public dashboard | [View interactive dashboard](https://public.tableau.com/app/profile/meroe.asgharbeigi/viz/WorkoraTask2-HealthcareDataVisualization/WorkoraClinicalInsights) |

## Portfolio extensions and native BI files

| Deliverable | Link |
|---|---|
| Creative healthcare report (2-page PDF) | [Open report](reports/creative_healthcare_report.pdf) |
| Tableau packaged workbook | [Download .twbx](tableau/Workora_Task_2_Healthcare_Data_Visualization.twbx) · [Tableau documentation](tableau/) |
| Power BI Desktop report | [Download .pbix](power-bi/Workora_Task_2_Healthcare_Data_Visualization.pbix) · [Power BI documentation](power-bi/) |
| Power BI Service report | [Open report](https://app.powerbi.com/groups/1dab85b5-c696-42fa-968e-e7c235d246d0/reports/d8bc1eae-d38b-475a-8415-293126b9b08a/7240dbe5e00930032201?experience=power-bi) (sign-in/access required) |
| Python notebook | [Explore notebook](analysis/healthcare_visualization.ipynb) |
| Reproducible script | [View script](analysis/build_visualizations.py) |

## Folder structure

| Folder | Contents |
|---|---|
| [tableau/](tableau/) | Native Tableau workbook and instructions |
| [power-bi/](power-bi/) | Native Power BI report and instructions |
| [reports/](reports/) | Required and creative PDF reports |
| [analysis/](analysis/) | Python script, Jupyter notebook and dependencies |
| [data/](data/) | [Outcome counts](data/outcome_counts.csv), [correlation matrix](data/correlation_matrix.csv), [pairwise sample sizes](data/correlation_pair_counts.csv), [diagnosis summary](data/diagnosis_summary.csv) |

Both BI reports use aggregate chart data derived from the Task 1 cleaned fictional hospital stays. No patient-level identifiers are published in Tableau.

## Key findings
- Heart failure patients averaged 66.0 years; asthma patients averaged 33.2 years (32.8-year difference).
- Improvement: 69.1% (429/621) in male records and 65.4% (375/573) in female records, a 3.6 percentage-point gap based on unrounded figures.
- Systolic/diastolic blood pressure correlation: r = 0.75. Weight/BMI: r = 0.82 (BMI uses weight in its formula).
- Stroke had the longest median stay (12 days); asthma the shortest (3 days).

## Reproduce

From the repository root, using Python 3.10+:

```bash
pip install -r task-02/analysis/requirements.txt
python task-02/analysis/build_visualizations.py
```

Open the notebook from `task-02/analysis/` to explore the charts interactively. The script imports the 1,200 cleaned stays from Task 1, verifies unique patient IDs, and leaves the source unchanged. The age histograms use identical 10-year bins and axes. Outcome shares use group-specific denominators; six records with missing sex are disclosed separately. Pearson correlations use pairwise complete data; the matrix has nine variables, including calculated BMI. HbA1c is omitted because it is diabetes-specific.

All records are fictional. The analysis is exploratory and not evidence of clinical effectiveness, causation, significance or quality of care.