import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.dummy import DummyClassifier

from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    precision_score,
    recall_score,
    roc_auc_score
)

df = pd.read_csv("data/cleaned_claims.csv")

print("Original records:", len(df))

df = df[
    df["assembly_lag_days"].notna()
    & df["age_at_injury"].between(1, 100)
    & ~df["claim_injury_type"].str.startswith(
        "1.", na=False
    )
].copy()

df["injured_in_county_name"] = (
    df["injured_in_county_name"].fillna("UNKNOWN")
)

# Define longer assembly lag as more than 30 days
df["long_lag"] = (
    df["assembly_lag_days"] > 30
).astype(int)

print("Modeling records:", len(df))

print("\nTARGET DISTRIBUTION")
print(df["long_lag"].value_counts())

print("\nTARGET PERCENTAGES")
print(df["long_lag"].value_counts(normalize=True) * 100)

X = df[
    ["age_at_injury", "injured_in_county_name"]
]

y = df["long_lag"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining records:", len(X_train))
print("Testing records:", len(X_test))

preprocessor = ColumnTransformer([
    (
        "numeric",
        StandardScaler(),
        ["age_at_injury"]
    ),
    (
        "categorical",
        OneHotEncoder(handle_unknown="ignore"),
        ["injured_in_county_name"]
    )
])

model = Pipeline([
    ("preprocessing", preprocessor),
    ("classifier", LogisticRegression(max_iter=1000))
])

model.fit(X_train, y_train)

baseline = DummyClassifier(
    strategy="most_frequent"
)

baseline.fit(X_train, y_train)

results = []

for name, estimator in [
    ("Baseline", baseline),
    ("Logistic Regression", model)
]:

    predictions = estimator.predict(X_test)

    probabilities = estimator.predict_proba(
        X_test
    )[:, 1]

    results.append({
        "model": name,

        "accuracy": accuracy_score(
            y_test, predictions
        ),

        "balanced_accuracy": balanced_accuracy_score(
            y_test, predictions
        ),

        "precision": precision_score(
            y_test, predictions, zero_division=0
        ),

        "recall": recall_score(
            y_test, predictions, zero_division=0
        ),

        "roc_auc": roc_auc_score(
            y_test, probabilities
        )
    })

results_df = pd.DataFrame(results)

print("\nMODEL EVALUATION")
print(results_df.to_string(index=False))

results_df.to_csv(
    "reports/model_results.csv",
    index=False
)

print("\nModel evaluation completed.")
print("Results saved to reports/model_results.csv")