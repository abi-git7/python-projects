# python-projects
No real patient data was used.

A CSV file of synthetic patient records with intentionally introduced errors was created with 7 columns:

1. patient_id
2. sample_id
3. test
4. value
5. unit
6. collected
7. completed

Errors introduced:
1. Missing values
2. Erroneous values (eg. negative or abnormally low/high results)
3. Turnaround time breaches (tests completed outside the allowed turnaround window)

This tracker flags both erroneous test results and turnaround time breaches.