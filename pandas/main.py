import pandas as pd

# Load dataset
df = pd.read_csv("students.csv")

# Basic view
print("First 5 rows:")
print(df.head())

print("\nLast 6 rows:")
print(df.tail(6))

# Data information
print("\nData Info:")
df.info()

print("\nStatistical Summary:")
print(df.describe())

print("\nShape of dataset:")
print(df.shape)

print("\nColumn names:")
print(df.columns)

# Selecting columns
print("\nName column:")
print(df["Name"])

print("\nName and Result columns:")
print(df[["Name", "Result"]])

# Filtering data
print("\nStudents who passed:")
print(df[df["Result"] == "Pass"])

print("\nStudents who failed with StudyHours < 5:")
print(df[(df["Result"] == "Fail") & (df["StudyHours"] < 5)])

# Creating new column using mapping
df["Grade"] = df["Result"].map({
    "Pass": "A",
    "Fail": "D"
})

print("\nData after adding Grade column:")
print(df)

# Adding Bonus column (FIXED: dynamic size instead of hardcoded list)
df["Bonus"] = range(1, len(df) + 1)

print("\nFinal Data with Bonus column:")
print(df)