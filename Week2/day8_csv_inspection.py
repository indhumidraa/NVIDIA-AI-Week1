
# NVIDIA Week 2 - Day 8
# Reading and inspecting CSV using Pandas

import pandas as pd

# Read CSV file
df = pd.read_csv("dataset/students.csv")

# Display first five rows
print("First Five Rows:")
print(df.head())

# Display last five rows
print("\nLast Five Rows:")
print(df.tail())

# Display number of rows and columns
print("\nDataset Shape:")
print(df.shape)

# Display column names
print("\nColumn Names:")
print(df.columns)

# Display data types
print("\nData Types:")
print(df.dtypes)

# Display dataset information
print("\nDataset Information:")
df.info()

# Statistical summary
print("\nStatistical Summary:")
print(df.describe())
