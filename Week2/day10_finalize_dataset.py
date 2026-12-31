
# NVIDIA Week 2 - Day 10
# Final cleaned dataset submission

import pandas as pd

# Read original dataset
df = pd.read_csv("dataset/students.csv")

print("Original Dataset Shape:", df.shape)

# Standardize text values
df["name"] = df["name"].str.strip().str.title()
df["department"] = df["department"].str.strip().str.upper()

# Remove duplicate records
df = df.drop_duplicates()

# Handle missing attendance
df["attendance"] = df["attendance"].fillna(
    df["attendance"].median()
)

# Save cleaned dataset
df.to_csv("dataset/cleaned_dataset.csv", index=False)

print("\nCleaned Dataset:")
print(df)

print("\nCleaned Dataset Shape:", df.shape)
print("\nMissing Values:")
print(df.isnull().sum())
print("\nDuplicate Records:", df.duplicated().sum())

print("\nCleaned dataset saved successfully!")
