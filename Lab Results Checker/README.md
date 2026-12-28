# Lab Results Validation Checker

WHAT THIS SCRIPT DOES

I built a lightweight Python pandas script that audits synthetic lab results from `lab_results_with_errors.csv` and flags data quality, value, and turnaround issues, then exportin the audited CSV with a semicolon-delimited Flags column.

PROBLEM 

Drawing from my own laboratory experience where manual result reviews are slow and error-prone, I built an MVP checker using a synthetic CSV of patient records (HbA1c, Glucose (fasting), and Glucose (random)) with 7 columns. Intentionally injected errors were then introduced.

CSV columns:
1. patient_id
2. sample_id
3. test
4. value
5. unit
6. collected
7. completed

Errors introduced:
1. Missing test values
2. Erroneous values (eg. negative or abnormally low/high results)
3. Turnaround time breaches (tests completed outside the allowed turnaround window)

VALIDATION RULES

| Rule / Mask | Condition | Flag Label 

1. | nan_mask | results['value'].isna() | 'Missing Test Value'
2. | neg_mask | (num_value < 0).fillna(False) | 'Check sample'
3. | glucose_oor_mask | Glucose test outside expected range of <5 and >=10  | 'Repeat Glucose'
4. | HBA1c_oor_mask | HBA1c outside of expected range of >=7 | 'Repeat HBA1c'
5. | ott_mask | Turnaround time exceeds threshold of 2 weeks | 'Out of Turnaround Time'

DEVELOPMENT AND AI USAGE

Built with AI assistance for debugging and syntax refinement. Problem refinement, validation rules, data checks, logic, and code review were designed and tested by me.
