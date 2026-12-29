import pandas as pd

df = pd.read_csv(
    "data/raw_claims.csv",
    dtype="string",
    keep_default_na=False,
    na_values=[""]
)

print("Original record count:", len(df))

date_columns = [
    "accident_date",
    "assembly_date",
    "ancr_date",
    "controverted_date"
]

numeric_columns = [
    "age_at_injury",
    "average_weekly_wage",
    "hearing_count"
]

for column in date_columns:
    df[column] = pd.to_datetime(
        df[column],
        errors="coerce"
    )

for column in numeric_columns:
    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    )

print(df.dtypes)

flags = pd.DataFrame(index=df.index)

flags["missing_accident_date"] = (
    df["accident_date"].isna()
)

flags["missing_assembly_date"] = (
    df["assembly_date"].isna()
)

flags["negative_assembly_lag"] = (
    df["assembly_date"] < df["accident_date"]
)

flags["age_requires_review"] = (
    (df["age_at_injury"] <= 0) |
    (df["age_at_injury"] > 100)
)

flags["negative_weekly_wage"] = (
    df["average_weekly_wage"] < 0
)

flags["zero_weekly_wage"] = (
    df["average_weekly_wage"] == 0
)

flags["negative_hearing_count"] = (
    df["hearing_count"] < 0
)

flags = flags.fillna(False)

print("\nVALIDATION RESULTS")
print(flags.sum())

lag = (
    df["assembly_date"].dt.normalize() -
    df["accident_date"].dt.normalize()
).dt.days

df["assembly_lag_days"] = lag.where(lag >= 0)

print("\nASSEMBLY LAG STATISTICS")

print(df["assembly_lag_days"].describe())

df["quality_flag_count"] = flags.sum(axis=1)

df.to_csv(
    "data/cleaned_claims.csv",
    index=False
)

validation_summary = pd.DataFrame({
    "flagged_records": flags.sum(),
    "percentage": flags.mean() * 100
})

validation_summary.to_csv(
    "reports/validation_summary.csv",
    index_label="validation_rule"
)

print("\nRecords with at least one review flag:")

print((df["quality_flag_count"] > 0).sum())

print("\nFinal record count:", len(df))