
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.metrics import (
    confusion_matrix,
    classification_report
)

# Load fraud detection results
df = pd.read_csv(
    "data/processed/fraud_detection_results.csv"
)

actual = df["Class"]

# Compare best individual rule with combined rules
for rule in ["Rule_3", "Suspicious"]:

    predicted = df[rule]

    print("\n EVALUATION:", rule)

    cm = confusion_matrix(
        actual, predicted, labels=[0, 1]
    )

    tn, fp, fn, tp = cm.ravel()

    print("True Positive:", tp)
    print("False Positive:", fp)
    print("True Negative:", tn)
    print("False Negative:", fn)

    print("\n CLASSIFICATION REPORT")
    print(
        classification_report(
            actual,
            predicted,
            zero_division=0
        )
    )

    plt.figure(figsize=(7, 5))

    sns.heatmap(
        cm,
        annot=True,
        fmt="d",
        cmap="Blues",
        xticklabels=["Normal", "Fraud"],
        yticklabels=["Normal", "Fraud"]
    )

    plt.title(f"Confusion Matrix - {rule}")
    plt.xlabel("Predicted Class")
    plt.ylabel("Actual Class")

    plt.tight_layout()
    plt.show()
