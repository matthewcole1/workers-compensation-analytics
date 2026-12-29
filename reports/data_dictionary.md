# Data Dictionary

## Dataset Overview

- Records: 46,445
- Original fields: 14
- Derived fields: 2
- Reporting period: January–December 2024
- Carrier: New York State Insurance Fund

## Field Definitions

| Field | Data Type | Description |
|---|---|---|
| claim_identifier | String | Unique claim identifier |
| accident_date | Date | Recorded date of injury |
| assembly_date | Date | Date the claim was assembled |
| ancr_date | Date | Recorded ANCR date |
| age_at_injury | Integer | Claimant age at injury |
| average_weekly_wage | Float | Reported average weekly wage |
| claim_injury_type | String | Claim injury classification |
| carrier_name | String | Insurance carrier name |
| carrier_type | String | Insurance carrier classification |
| injured_in_county_name | String | County where injury occurred |
| hearing_count | Integer | Number of claim hearings |
| controverted_date | Date | Recorded date the claim was disputed |
| highest_process | String | Highest recorded claim process |
| atty_rep_ind | String | Attorney representation indicator |
| assembly_lag_days | Numeric | Days between accident and assembly |
| quality_flag_count | Integer | Number of triggered validation flags |

## Derived Fields

### assembly_lag_days
Calculated by subtracting accident_date from
assembly_date.

Missing or negative durations are excluded
from lag calculations.

### quality_flag_count
Counts the number of data quality validation
rules triggered by each record.

A flagged record requires review and does not
necessarily contain an error.