
import pandas as pd
import numpy as np

#  Load dataset
df = pd.read_csv("data/raw/creditcard.csv")

#  Display first 5 rows
print("\n FIRST FIVE TRANSACTIONS")
print(df.head())

#  Dataset shape
print("\n DATASET SHAPE")
print(df.shape)

#  Column information
print("\n COLUMN INFORMATION")
print(df.info())

#  Statistical summary
print("\n STATISTICAL SUMMARY")
print(df.describe())

#   Missing values
print("\n MISSING VALUES")
print(df.isnull().sum())

#  Duplicate records
print("\n DUPLICATE RECORDS")
print(df.duplicated().sum())

#  Fraud distribution
print("\n FRAUD DISTRIBUTION")
print(df["Class"].value_counts())

#  Fraud percentage
print("\n FRAUD PERCENTAGE")
print(df["Class"].value_counts(normalize=True) * 100)
