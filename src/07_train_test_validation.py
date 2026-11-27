
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix

# Load dataset
df = pd.read_csv("data/processed/creditcard_cleaned.csv")

# Separate features and target
X = df.drop(columns=["Class"])
y = df["Class"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\n TRAINING DATA")
print("Rows:", len(X_train))
print("Fraud:", y_train.sum())

print("\n TESTING DATA")
print("Rows:", len(X_test))
print("Fraud:", y_test.sum())

# Apply existing Rule 3 to test data
predictions = (
    (X_test["V14"] < -5) |
    (X_test["V12"] < -5) |
    (X_test["V10"] < -5)
).astype(int)

print("\n TEST DATA PERFORMANCE")
print(classification_report(
    y_test,
    predictions,
    zero_division=0,
    digits=4
))

print("\n CONFUSION MATRIX")
print(confusion_matrix(y_test, predictions))
