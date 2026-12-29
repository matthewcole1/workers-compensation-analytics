# Workers' Compensation Claims — Analytical Findings

## 1. Executive Summary

This project analyzed 46,445 workers' compensation
claims assembled in 2024 using Python, SQL, Excel,
and statistical modeling.

## 2. Key Findings

- July recorded the highest claim volume (4,171).
- November recorded the lowest claim volume (3,281).
- Average assembly lag was 42.1 days, compared
  with a median of 8 days.
- June recorded the highest average assembly lag
  at 55.07 days.

The difference between the mean and median suggests
a right-skewed distribution with unusually long delays.

## 3. Data Quality

- No duplicate claim identifiers were identified.
- 163 claims had missing accident dates.
- 86 claims had negative assembly lag values.
- 30,621 claims had reported zero weekly wages.
- 30,700 claims triggered at least one review flag.

Zero wages were concentrated in cancelled,
non-compensable, and medical-only claims.
These values may reflect reporting practices
rather than data errors.

## 4. Statistical Modeling

A logistic regression model was developed to
predict assembly delays exceeding 30 days.

- Accuracy: 83.76%
- Balanced accuracy: 50.00%
- Precision: 0.00%
- Recall: 0.00%
- ROC-AUC: 0.5412

The model showed limited predictive performance
and failed to identify delayed claims at the
default classification threshold.

## 5. Recommendations

- Investigate unusually long assembly delays.
- Establish data validation rules for inconsistent dates.
- Verify wage reporting requirements by injury type.
- Monitor monthly claim volumes and assembly lag.
- Evaluate additional predictive features and
  approaches to address class imbalance.

## 6. Limitations

Assembly lag measures the time between the recorded
accident date and assembly date. It does not directly
measure NYSIF's internal processing time.

Review flags indicate records requiring investigation,
not confirmed data errors.