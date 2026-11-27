
import pandas as pd

# Load working dataset
df = pd.read_csv("data/processed/creditcard_cleaned.csv")

# Separate normal and fraud transactions
normal = df[df["Class"] == 0]
fraud = df[df["Class"] == 1]

print("\n NORMAL TRANSACTIONS")
print("Total:", len(normal))
print("Average Amount:", normal["Amount"].mean())
print("Median Amount:", normal["Amount"].median())
print("Maximum Amount:", normal["Amount"].max())

print("\n FRAUD TRANSACTIONS")
print("Total:", len(fraud))
print("Average Amount:", fraud["Amount"].mean())
print("Median Amount:", fraud["Amount"].median())
print("Maximum Amount:", fraud["Amount"].max())

# High-value transaction analysis
threshold = 1000

high_value = df[df["Amount"] > threshold]
print("\n HIGH VALUE TRANSACTIONS")
print("Threshold:", threshold)
print("Total:", len(high_value))
print("\n HIGH VALUE CLASS DISTRIBUTION")
print(high_value["Class"].value_counts())
# Fraud rate among high-value transactions
if len(high_value) > 0:
    fraud_rate = high_value["Class"].mean() * 100
    print("High Value Fraud Rate:", round(fraud_rate, 4), "%")
