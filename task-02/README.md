# Task 2 - Healthcare Data Visualization

**Meroe Asgharbeigi | Workora Healthcare & Pharmacy Data Analytics**

## Submission
- [Visual clinical report (PDF)](visual_clinical_report.pdf) - the six-page required assignment.
- [Creative healthcare report (PDF)](creative_healthcare_report.pdf) - optional portfolio extension exploring hospital stay, improvement and 30-day readmission by diagnosis.
- [Python notebook](healthcare_visualization.ipynb) and [reproducible script](build_visualizations.py).
- [Cleaned source data from Task 1](../task-01/data/patients_clean.csv).
- Supporting tables: [outcome counts](outcome_counts.csv), [correlation matrix](correlation_matrix.csv), [pairwise sample sizes](correlation_pair_counts.csv), [diagnosis summary](diagnosis_summary.csv).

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