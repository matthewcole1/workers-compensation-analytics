# Workers' Compensation Claims Analytics

## Project Overview

An end-to-end data analytics project examining
46,445 New York State Insurance Fund workers'
compensation claims assembled in 2024.

The project evaluates claim trends, assembly lag,
data quality, and statistical modeling opportunities
using publicly available data.

## Technologies

- Python
- pandas
- REST API / JSON
- SQL / SQLite
- scikit-learn
- Microsoft Excel
- Git / GitHub

## Project Objectives

- Extract public claims data through a REST API.
- Identify missing, duplicate, and inconsistent data.
- Transform and validate claim records.
- Analyze monthly trends and injury classifications.
- Develop and evaluate a predictive model.
- Visualize key performance indicators.
- Document findings and recommend improvements.

## Key Results

| Metric | Result |
|---|---:|
| Total claims | 46,445 |
| Unique claim identifiers | 46,445 |
| Valid assembly lag records | 46,196 |
| Average assembly lag | 42.1 days |
| Median assembly lag | 8 days |
| Zero-wage rate | 65.93% |
| Review flag rate | 66.10% |

## Data Pipeline

REST API → Python Extraction → Data Validation
→ Data Cleaning → SQLite → SQL Analysis
→ Statistical Modeling → Excel Dashboard

## Statistical Modeling

A logistic regression model was evaluated to
classify claims with assembly lags exceeding 30 days.

| Metric | Baseline | Logistic Regression |
|---|---:|---:|
| Accuracy | 83.76% | 83.76% |
| Balanced Accuracy | 50.00% | 50.00% |
| Precision | 0.00% | 0.00% |
| Recall | 0.00% | 0.00% |
| ROC-AUC | 0.5000 | 0.5412 |

The model demonstrated limited predictive performance.
Class imbalance and additional predictive variables
should be investigated before operational use.

## Excel Dashboard

The dashboard visualizes:

- Monthly claim volume
- Monthly average assembly lag
- Claims by injury type
- Zero-wage rate by injury type
- Key performance indicators

[View Excel Dashboard](reports/NYSIF_Claims_Analytics.xlsx)

## Documentation

- [Analytical Findings](reports/findings.md)
- [Data Dictionary](reports/data_dictionary.md)

## Limitations

Assembly lag does not directly measure NYSIF's
internal processing time. Data quality flags require
further investigation and do not establish errors.

## Author

Matthew Cole