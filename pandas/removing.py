import pandas as pd

# Load dataset
df = pd.read_csv("output.csv")

print("Original Data:")
print(df)

# Drop column safely (avoid error if column not found)
if "age" in df.columns:
    df.drop(columns="age", inplace=True)

print("\nAfter dropping 'age' column:")
print(df)

# Check missing values
print("\nMissing values before cleaning:")
print(df.isnull().sum())

# Fill missing values in 'marks' with mean (safe method)
if "marks" in df.columns:
    df["marks"] = df["marks"].fillna(df["marks"].mean())

print("\nAfter filling missing values in 'marks':")
print(df)