import requests
import pandas as pd

url = "https://data.ny.gov/resource/jshw-gkgu.json"

columns = [
    "claim_identifier",
    "accident_date",
    "assembly_date",
    "ancr_date",
    "age_at_injury",
    "average_weekly_wage",
    "claim_injury_type",
    "carrier_name",
    "carrier_type",
    "injured_in_county_name",
    "hearing_count",
    "controverted_date",
    "highest_process",
    "atty_rep_ind"
]

condition = """
assembly_date >= '2024-01-01T00:00:00'
AND assembly_date < '2025-01-01T00:00:00'
AND carrier_type = '2A. SIF'
"""

records = []
page_size = 10000

while True:

    params = {
        "$select": ", ".join(columns),
        "$where": condition,
        "$limit": page_size,
        "$offset": len(records),
        "$order": "claim_identifier ASC"
    }

    response = requests.get(
        url,
        params=params,
        timeout=60
    )

    response.raise_for_status()

    batch = response.json()

    records.extend(batch)

    print(f"Records extracted: {len(records)}")

    if len(batch) < page_size:
        break

if not records:
    raise ValueError("No claims were returned.")

df = pd.DataFrame(records).reindex(columns=columns)

print("\nDataset shape:", df.shape)

# Save the original data
df.to_csv("data/raw_claims.csv", index=False)

# Create data quality report
quality_report = pd.DataFrame({
    "data_type": df.dtypes,
    "missing_count": df.isna().sum(),
    "missing_percentage": df.isna().mean() * 100,
    "unique_values": df.nunique()
})

quality_report = quality_report.sort_values(
    by="missing_percentage",
    ascending=False
)

print("\nDATA QUALITY REPORT")
print(quality_report.to_string())

print("\nDuplicate rows:", df.duplicated().sum())

print(
    "Duplicate claim identifiers:",
    df["claim_identifier"].dropna().duplicated().sum()
)

quality_report.to_csv(
    "reports/data_quality_report.csv",
    index_label="column"
)