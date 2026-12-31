
# NVIDIA Week 2 - Day 9
# Identifying data quality issues

import pandas as pd

df = pd.read_csv("dataset/students.csv")

print("Original Dataset:")
print(df)

# Identify missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Identify duplicate records
print("\nDuplicate Records:")
print(df[df.duplicated()])

# Identify inconsistent department names
print("\nDepartment Values Before Cleaning:")
print(df["department"].unique())

# Clean inconsistent values
df["department"] = df["department"].str.strip().str.upper()
df["name"] = df["name"].str.strip().str.title()

# Remove duplicate records
df = df.drop_duplicates()

# Handle missing attendance using the column median
df["attendance"] = df["attendance"].fillna(
    df["attendance"].median()
)

print("\nCleaned Dataset:")
print(df)

print("\nRemaining Missing Values:")
print(df.isnull().sum())

print("\nRemaining Duplicate Records:", df.duplicated().sum())
