
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("data/raw/creditcard.csv")
# 1. Fraud vs Normal Transactions
plt.figure(figsize=(8, 5))
ax = sns.countplot(data=df, x="Class")
ax.set_yscale("log")
plt.title("Normal vs Fraud Transactions")
plt.xlabel("Transaction Class (0 = Normal, 1 = Fraud)")
plt.ylabel("Number of Transactions (Log Scale)")
for container in ax.containers:
    ax.bar_label(container)
plt.tight_layout()
plt.show()
# 2. Transaction Amount Distribution
plt.figure(figsize=(8, 5))
sns.histplot(data=df, x="Amount", bins=50)
plt.title("Transaction Amount Distribution")
plt.xlabel("Transaction Amount")
plt.ylabel("Frequency")
plt.show()
# 3. Fraud vs Normal Transaction Amount
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="Class", y="Amount")
plt.title("Transaction Amount: Normal vs Fraud")
plt.xlabel("Class (0 = Normal, 1 = Fraud)")
plt.ylabel("Amount")
plt.show()
# 4. Fraud Percentage
fraud_percentage = df["Class"].value_counts(normalize=True) * 100

print("Transaction Percentage:")
print(fraud_percentage)
