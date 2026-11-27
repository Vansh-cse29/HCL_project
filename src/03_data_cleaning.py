
import pandas as pd

# Load dataset
df = pd.read_csv("data/raw/creditcard.csv")
print("\n ORIGINAL DATASET")
print("Total Rows:", len(df))
# Check missing values
print("\n MISSING VALUES")
print("Total Missing Values:", df.isnull().sum().sum())
# Check duplicates
print("\n DUPLICATE RECORDS")
print("Total Duplicates:", df.duplicated().sum())
# Check duplicate distribution
duplicate_rows = df[df.duplicated(keep=False)]
print("\n CLASS DISTRIBUTION IN DUPLICATE GROUPS")
print(duplicate_rows["Class"].value_counts())
# Check class distribution before cleaning
print("\n ORIGINAL CLASS DISTRIBUTION")
print(df["Class"].value_counts())
# Save a working copy without deleting duplicates
df.to_csv("data/processed/creditcard_cleaned.csv", index=False)

print("\n DATASET SAVED SUCCESSFULLY")
print("Final Rows:", len(df))
