import sqlite3
import pandas as pd

raw = pd.read_csv(
    "data/raw_claims.csv",
    dtype="string",
    keep_default_na=False,
    na_values=[""]
)

clean = pd.read_csv(
    "data/cleaned_claims.csv",
    dtype={"claim_identifier": "string"},
    keep_default_na=False,
    na_values=[""]
)

conn = sqlite3.connect("data/claims.db")

raw.to_sql(
    "raw_claims",
    conn,
    if_exists="replace",
    index=False
)

clean.to_sql(
    "clean_claims",
    conn,
    if_exists="replace",
    index=False
)

print("Database created successfully.")

print("Raw records:", len(raw))
print("Clean records:", len(clean))

print(
    "Claim identifiers match:",
    set(raw["claim_identifier"].dropna()) ==
    set(clean["claim_identifier"].dropna())
)

conn.close()