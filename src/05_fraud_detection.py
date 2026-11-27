
import pandas as pd
from sklearn.metrics import precision_score, recall_score, f1_score

# Load dataset
df = pd.read_csv("data/processed/creditcard_cleaned.csv")

# Rule 1: High transaction amount
df["Rule_1"] = (df["Amount"] > 1000).astype(int)

# Rule 2: Unusually high transaction amount
amount_threshold = df["Amount"].quantile(0.99)
df["Rule_2"] = (df["Amount"] > amount_threshold).astype(int)

# Rule 3: Anomalous anonymized features
# These thresholds are experimental
df["Rule_3"] = (
    (df["V14"] < -5) |
    (df["V12"] < -5) |
    (df["V10"] < -5)
).astype(int)

# Combined fraud detection
df["Suspicious"] = (
    (df["Rule_1"] == 1) |
    (df["Rule_2"] == 1) |
    (df["Rule_3"] == 1)
).astype(int)

print("\n FRAUD DETECTION RESULTS")
print("Total Transactions:", len(df))
print("Actual Fraud:", df["Class"].sum())
print("Suspicious Transactions:", df["Suspicious"].sum())

# Evaluate rules
print("\n RULE PERFORMANCE")

for rule in ["Rule_1", "Rule_2", "Rule_3", "Suspicious"]:
    precision = precision_score(
        df["Class"], df[rule], zero_division=0
    )
    recall = recall_score(
        df["Class"], df[rule], zero_division=0
    )
    f1 = f1_score(
        df["Class"], df[rule], zero_division=0
    )
    print(f"\n{rule}")
    print("Precision:", round(precision, 4))
    print("Recall:", round(recall, 4))
    print("F1 Score:", round(f1, 4))
# Save results
df.to_csv(
    "data/processed/fraud_detection_results.csv",
    index=False
)
print("\n Fraud detection results saved successfully!")
