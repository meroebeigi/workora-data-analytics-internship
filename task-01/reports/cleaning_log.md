# Workora Healthcare & Pharmacy Data Analytics — Task 1
**Healthcare Data Cleaning & Understanding**
**Meroe Asgharbeigi**

## A. Row reconciliation and integrity
Raw source: 1,220 stays and 23 columns. 20 distinct IDs occurred twice (40 rows). Exact copies were removed first. For conflicting IDs the original first record was retained, because no independent evidence identifies the correct value. Both original values are preserved in removed_rows.csv. No row was removed solely for incomplete or unusual clinical values.

| Stage | Rows |
| --- | --- |
| Raw records | 1220 |
| Exact copies removed | 14 |
| Conflicting duplicates removed | 6 |
| Remaining unique IDs | 1200 |

## B. Pre-clean missing-value audit
Counts refer to all original rows, before deduplication. Expected HbA1c blanks outside diabetes: 1,013. Missing HbA1c among diabetes stays: 18. Unknown sex: 6. These are not filled with estimates.

| Field | Raw blanks |
| --- | --- |
| DateOfBirth | 7 |
| Dosage | 15 |
| BloodPressure | 20 |
| HeartRate | 10 |
| WeightKg | 12 |
| HeightCm | 8 |
| HbA1c | 1031 |
| ComorbidityCount | 11 |

## C. Initial numeric screening
Raw numeric values outside the supplied exercise ranges include convertible height and HbA1c units. These are not necessarily errors after conversion.

| Field | Raw range violations |
| --- | --- |
| Age | 4 |
| HeartRate | 3 |
| WeightKg | 2 |
| HeightCm | 10 |
| HbA1c | 2 |
| ComorbidityCount | 0 |
| PriorAdmissions12M | 0 |
| LengthOfStayDays | 3 |

## D. Complete action log
Raw counts are a non-mutating rule audit. Retained counts reflect actual cleaned rows. Counts can overlap because one stay may need multiple changes. Duplicate removals are listed in section A; the retained conflict note is counted here.

| Problem / action | Raw | Retained | Reason |
| --- | --- | --- | --- |
| Admission and discharge dates swapped back | 2 | 2 | Restore the logical order using the exercise rule. |
| Age recalculated from dates | 12 | 12 | Derive the value from valid dates rather than trusting inconsistent text. |
| Blood pressure numbers swapped back | 4 | 4 | Restore the logical order using the exercise rule. |
| BloodPressure missing, left blank unless derivable | 20 | 20 | Do not invent unavailable clinical information. |
| BloodPressure split into numeric columns | 1200 | 1180 | Make numeric values and units independently analyzable. |
| ComorbidityCount missing, left blank unless derivable | 11 | 11 | Do not invent unavailable clinical information. |
| Conflicting PatientID, first record kept | 0 | 6 | No independent evidence; preserve the first record and log differences. |
| DateOfBirth after admission, blanked | 1 | 1 | Value fails a supplied range or logic rule; do not guess a correction. |
| DateOfBirth converted to ISO | 410 | 403 | Use consistent dates or units; deterministic conversion. |
| DateOfBirth missing, left blank unless derivable | 7 | 7 | Do not invent unavailable clinical information. |
| Diagnosis standardized from ICD10 | 24 | 24 | Normalize equivalent labels / whitespace; ICD10 provides the canonical diagnosis. |
| Diagnosis whitespace trimmed | 1 | 1 | Normalize equivalent labels / whitespace; ICD10 provides the canonical diagnosis. |
| Diastolic outside exercise range, blanked | 1 | 1 | Value fails a supplied range or logic rule; do not guess a correction. |
| Died with readmission Yes, blanked | 2 | 2 | Value fails a supplied range or logic rule; do not guess a correction. |
| Dosage missing, left blank unless derivable | 15 | 15 | Do not invent unavailable clinical information. |
| Dosage split into value and unit | 1205 | 1185 | Make numeric values and units independently analyzable. |
| Dose grams converted to mg | 54 | 53 | Use consistent dates or units; deterministic conversion. |
| Dose outside exercise range or unit mismatch, blanked | 5 | 4 | Value fails a supplied range or logic rule; do not guess a correction. |
| FollowUpBooked label standardized or unknown blanked | 7 | 7 | Do not invent unavailable clinical information. |
| HbA1c missing, left blank unless derivable | 18 | 17 | Do not invent unavailable clinical information. |
| HbA1c mmol/mol converted to percent | 2 | 2 | Use consistent dates or units; deterministic conversion. |
| HeartRate missing, left blank unless derivable | 10 | 10 | Do not invent unavailable clinical information. |
| HeartRate outside exercise range, blanked | 3 | 3 | Value fails a supplied range or logic rule; do not guess a correction. |
| Height metres converted to cm | 10 | 10 | Use consistent dates or units; deterministic conversion. |
| HeightCm missing, left blank unless derivable | 8 | 8 | Do not invent unavailable clinical information. |
| Invalid DateOfBirth, blanked | 2 | 2 | Value fails a supplied range or logic rule; do not guess a correction. |
| LengthOfStayDays recalculated from dates | 8 | 8 | Derive the value from valid dates rather than trusting inconsistent text. |
| Sex label standardized | 18 | 17 | Normalize equivalent labels / whitespace; ICD10 provides the canonical diagnosis. |
| Sex unknown, blanked | 6 | 6 | Do not invent unavailable clinical information. |
| Sex whitespace trimmed | 9 | 9 | Normalize equivalent labels / whitespace; ICD10 provides the canonical diagnosis. |
| Systolic outside exercise range, blanked | 2 | 2 | Value fails a supplied range or logic rule; do not guess a correction. |
| WeightKg missing, left blank unless derivable | 12 | 12 | Do not invent unavailable clinical information. |
| WeightKg outside exercise range, blanked | 2 | 2 | Value fails a supplied range or logic rule; do not guess a correction. |

## E. Numerical descriptive statistics
SD is sample standard deviation. HbA1c uses only diabetes stays. Medication summaries are separated by medicine and unit; combining doses across medications would be misleading.

| Metric / scope | n | Missing | Mean | Median | SD | Min | Max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Age / All stays | 1200 | 0 | 56.35 | 58.0 | 15.22 | 18 | 94 |
| HeartRate / All stays | 1187 | 13 | 81.16 | 81 | 11.13 | 48 | 121 |
| WeightKg / All stays | 1186 | 14 | 68.08 | 67.45 | 13.5 | 32.0 | 118.3 |
| HeightCm / All stays | 1192 | 8 | 161.33 | 161.0 | 9.1 | 136 | 186 |
| HbA1c / Diabetes only | 186 | 17 | 8.47 | 8.55 | 1.41 | 5.9 | 12.1 |
| ComorbidityCount / All stays | 1189 | 11 | 2.15 | 2 | 1.57 | 0 | 8 |
| PriorAdmissions12M / All stays | 1200 | 0 | 0.94 | 1.0 | 1.08 | 0 | 7 |
| LengthOfStayDays / All stays | 1200 | 0 | 7.85 | 7.0 | 4.38 | 1 | 28 |
| Systolic / All stays | 1178 | 22 | 119.97 | 120.0 | 14.49 | 92 | 166 |
| Diastolic / All stays | 1179 | 21 | 72.81 | 73 | 10.17 | 52 | 113 |
| DoseValue / Amlodipine (mg) | 87 | 1 | 7.13 | 5.0 | 2.49 | 5.0 | 10.0 |
| DoseValue / Amoxicillin-clavulanate (mg) | 80 | 2 | 625.0 | 625.0 | 0.0 | 625.0 | 625.0 |
| DoseValue / Aspirin (mg) | 60 | 0 | 105.0 | 75.0 | 37.05 | 75.0 | 150.0 |
| DoseValue / Atorvastatin (mg) | 43 | 1 | 59.53 | 40.0 | 20.23 | 40.0 | 80.0 |
| DoseValue / Bisoprolol (mg) | 74 | 0 | 3.58 | 2.5 | 1.25 | 2.5 | 5.0 |
| DoseValue / Budesonide (mcg) | 72 | 2 | 325.0 | 400.0 | 97.5 | 200.0 | 400.0 |
| DoseValue / Ceftriaxone (mg) | 61 | 6 | 1459.02 | 1000.0 | 502.45 | 1000.0 | 2000.0 |
| DoseValue / Clopidogrel (mg) | 55 | 0 | 75.0 | 75.0 | 0.0 | 75.0 | 75.0 |
| DoseValue / Furosemide (mg) | 123 | 3 | 51.38 | 40.0 | 18.12 | 40.0 | 80.0 |
| DoseValue / Glimepiride (mg) | 57 | 0 | 1.44 | 1.0 | 0.5 | 1.0 | 2.0 |
| DoseValue / Insulin glargine (units) | 79 | 0 | 15.82 | 16.0 | 3.92 | 10.0 | 20.0 |
| DoseValue / Metformin (mg) | 66 | 1 | 734.85 | 500.0 | 251.45 | 500.0 | 1000.0 |
| DoseValue / Salbutamol (mcg) | 50 | 1 | 152.0 | 200.0 | 50.47 | 100.0 | 200.0 |
| DoseValue / Sevelamer (mg) | 45 | 1 | 800.0 | 800.0 | 0.0 | 800.0 | 800.0 |
| DoseValue / Telmisartan (mg) | 85 | 1 | 61.65 | 80.0 | 20.05 | 40.0 | 80.0 |
| DoseValue / Tiotropium (mcg) | 144 | 0 | 18.0 | 18.0 | 0.0 | 18.0 | 18.0 |

## F. Categorical descriptive statistics
Percentages use all 1,200 cleaned stays, including missing categories.

| Attribute | Category | n | % |
| --- | --- | --- | --- |
| Sex | Male | 621 | 51.75 |
| Sex | Female | 573 | 47.75 |
| Sex | (Missing) | 6 | 0.5 |
| HospitalSite | Pune | 578 | 48.17 |
| HospitalSite | Nagpur | 387 | 32.25 |
| HospitalSite | Nashik | 235 | 19.58 |
| Diagnosis | Type 2 Diabetes | 203 | 16.92 |
| Diagnosis | Hypertension | 174 | 14.5 |
| Diagnosis | Stroke | 159 | 13.25 |
| Diagnosis | Pneumonia | 149 | 12.42 |
| Diagnosis | COPD | 144 | 12.0 |
| Diagnosis | Heart Failure | 143 | 11.92 |
| Diagnosis | Asthma | 125 | 10.42 |
| Diagnosis | Chronic Kidney Disease | 103 | 8.58 |
| ICD10 | E11 | 203 | 16.92 |
| ICD10 | I10 | 174 | 14.5 |
| ICD10 | I63 | 159 | 13.25 |
| ICD10 | J18 | 149 | 12.42 |
| ICD10 | J44 | 144 | 12.0 |
| ICD10 | I50 | 143 | 11.92 |
| ICD10 | J45 | 125 | 10.42 |
| ICD10 | N18 | 103 | 8.58 |
| PrimaryMedication | Tiotropium | 144 | 12.0 |
| PrimaryMedication | Furosemide | 126 | 10.5 |
| PrimaryMedication | Amlodipine | 88 | 7.33 |
| PrimaryMedication | Telmisartan | 86 | 7.17 |
| PrimaryMedication | Amoxicillin-clavulanate | 82 | 6.83 |
| PrimaryMedication | Insulin glargine | 79 | 6.58 |
| PrimaryMedication | Bisoprolol | 74 | 6.17 |
| PrimaryMedication | Budesonide | 74 | 6.17 |
| PrimaryMedication | Ceftriaxone | 67 | 5.58 |
| PrimaryMedication | Metformin | 67 | 5.58 |
| PrimaryMedication | Aspirin | 60 | 5.0 |
| PrimaryMedication | Glimepiride | 57 | 4.75 |
| PrimaryMedication | Clopidogrel | 55 | 4.58 |
| PrimaryMedication | Salbutamol | 51 | 4.25 |
| PrimaryMedication | Sevelamer | 46 | 3.83 |
| PrimaryMedication | Atorvastatin | 44 | 3.67 |
| DoseUnit | mg | 836 | 69.67 |
| DoseUnit | mcg | 266 | 22.17 |
| DoseUnit | units | 79 | 6.58 |
| DoseUnit | (Missing) | 19 | 1.58 |
| TreatmentOutcome | Improved | 807 | 67.25 |
| TreatmentOutcome | Stable | 296 | 24.67 |
| TreatmentOutcome | Worsened | 97 | 8.08 |
| DischargeDisposition | Home | 796 | 66.33 |
| DischargeDisposition | Home care | 166 | 13.83 |
| DischargeDisposition | Rehabilitation | 136 | 11.33 |
| DischargeDisposition | Transferred | 66 | 5.5 |
| DischargeDisposition | Died | 36 | 3.0 |
| FollowUpBooked | Yes | 895 | 74.58 |
| FollowUpBooked | No | 305 | 25.42 |
| Readmitted30Days | No | 1056 | 88.0 |
| Readmitted30Days | Yes | 142 | 11.83 |
| Readmitted30Days | (Missing) | 2 | 0.17 |

## G. Findings and validation
1. Mean age was 56.35 years (median 58; range 18–94). 2. Type 2 Diabetes was the most frequent diagnosis (203 stays; 16.92%), followed by Hypertension (174; 14.50%) and Stroke (159; 13.25%). 3. Length of stay ranged from 1 to 28 days, with mean 7.85 and median 7 days. All 1,200 IDs are unique. Range, date-derived length of stay, blood pressure ordering and readmission logic assertions passed. The 1,014 HbA1c blanks in the clean data comprise 997 expected non-diabetes blanks and 17 missing diabetes results. This is fictional training data; no clinical decisions should be made from these findings.
