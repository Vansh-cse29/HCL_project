
import pandas as pd
from sklearn.model_selection import train_test_split

# Load original working dataset
df = pd.read_csv("data/processed/creditcard_cleaned.csv")

# Identify unique transaction patterns
print("\n ORIGINAL ROWS:", len(df))
print("EXACT DUPLICATES:", df.duplicated().sum())

# Remove exact duplicates for this validation experiment
unique_df = df.drop_duplicates().copy()

print("UNIQUE ROWS:", len(unique_df))

# Split unique records
X = unique_df.drop(columns=["Class"])
y = unique_df["Class"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\n TRAIN ROWS:", len(X_train))
print("TEST ROWS:", len(X_test))

# Check identical feature rows across sets
train_keys = pd.util.hash_pandas_object(
    X_train, index=False
)

test_keys = pd.util.hash_pandas_object(
    X_test, index=False
)

overlap = test_keys.isin(set(train_keys))

print("OVERLAPPING FEATURE ROWS:", overlap.sum())

# Evaluate Rule 3 on deduplicated test set
predictions = (
    (X_test["V14"] < -5) |
    (X_test["V12"] < -5) |
    (X_test["V10"] < -5)
).astype(int)

from sklearn.metrics import classification_report, confusion_matrix

print("\n TEST CLASSIFICATION REPORT")
print(classification_report(
    y_test,
    predictions,
    digits=4,
    zero_division=0
))

print("\n CONFUSION MATRIX")
print(confusion_matrix(y_test, predictions))
