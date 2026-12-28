from pathlib import Path
import pandas as pd
import numpy as np

base_dir = Path(__file__).resolve().parent
results = pd.read_csv(base_dir / "lab_results_with_errors.csv")
print(results.info())

#NaN check
print(results.isna().sum())
nan_mask = results['value'].isna()

#neg check
num_value = pd.to_numeric(results['value'], errors='coerce')
neg_mask = (num_value < 0).fillna(False)
print("\nNeg values:", int(neg_mask.sum()))
print(results.loc[neg_mask])

#low/high values Glucose results
is_glucose = results['test'].isin(['Glucose (random)', 'Glucose (fasting)'])
out_of_range_mask = (num_value < 5) | (num_value >=10) 
glucose_oor = (is_glucose & out_of_range_mask).fillna(False)
print('\nOut-of-range glucose values:', int(glucose_oor.sum()))
print(results.loc[glucose_oor])

#high values HBA1c results
is_HBA1c = results['test'].isin(['HBA1c'])
HBA1c_oor = (is_HBA1c & (num_value >= 7)).fillna(False)
print('\nOut-of-range HBA1c values:', int(HBA1c_oor.sum()))
print(results.loc[HBA1c_oor])

#Out of Turnaround time results(oTTT) (cutoff = 2 weeks)
collected_dt = pd.to_datetime(results['collected'], dayfirst=True, errors = 'coerce')
completed_dt = pd.to_datetime(results['completed'], dayfirst=True, errors = 'coerce')
turnaround = completed_dt - collected_dt
ott_mask = (turnaround > pd.Timedelta(weeks=2)).fillna(False)
print("\noTTT count:", int(ott_mask.sum()))
print(results.loc[ott_mask])

#flagging rules
flag_rules = [
    (nan_mask, 'Missing Test Values'),
    (neg_mask, 'Check Sample'),
    (glucose_oor, 'Repeat Glucose'),
    (HBA1c_oor, 'Repeat HBA1c'),
    (ott_mask, 'Out of Turnaround Time')
]

#flagging
flag_values = np.empty(len(results), dtype=object)
for i in range(len(results)):
    row_flags = [label for mask, label in flag_rules if mask.iat[i]]
    flag_values[i] = ';'.join(row_flags) if row_flags else ''

results['Flags'] = flag_values
results.to_csv(base_dir/ 'lab_reults_flags.csv', index = False)