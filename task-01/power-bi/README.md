# Healthcare Data Quality & Patient Insights — Power BI

A separate portfolio extension for Workora Task 1, authored in Power BI Service from the cleaned fictional hospital-stay dataset. The required cleaning submission and the creative PDF are unchanged.

## Files

- [Workora_Healthcare_Analytics.pbix](Workora_Healthcare_Analytics.pbix) — native Power BI report with an imported data model. Download and open in Power BI Desktop.

## Report pages

| Page | Visuals |
|---|---|
| Patient overview | Four KPI cards, diagnosis counts, age-band distribution |
| Data quality | Before/after range and repeated-ID counts, dosage completeness |
| Hospital activity | Mean stay days by site, 30-day readmission counts by site, monthly admission trend (Jan 2025–Jun 2026) |

## Model and interpretation

- `Patients`: 1,200 unique fictional records, sourced from [`patients_clean.csv`](../data/patients_clean.csv) using Power Query. Dates and numeric fields are converted; age band, admission month, numeric readmission flag and dosage status are derived. Date of birth is excluded from the report model because it is not required for these visuals.
- `Quality audit`: a separate two-row snapshot of the cleaning audit; it is deliberately not joined to patient records or changed by patient selections.
- Distinct patient ID count is 1,200; mean age is 56.35 years; mean stay is 7.85 days; 142 records have a positive readmission flag. Counts of readmissions are not readmission rates or risk-adjusted performance comparisons.
- Missing doses remain blank: 19 records (1.58%). The audit comparison shows 20 repeated-ID records and 24 out-of-range events before cleaning, both zero afterward.
- Data are fictional and the charts are descriptive, not clinical advice or causal evidence. Power BI chart selections cross-filter the patient visuals; a Type 2 Diabetes selection was verified to return 203 patients.

The report was saved in a personal Power BI workspace. The PBIX is the portable submission artifact; its imported data is a snapshot, not a configured scheduled refresh. The service report is not published to the public web.
