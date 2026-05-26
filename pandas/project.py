import pandas as pd
df = pd.read_csv("students.csv")

print(df.head())
print(df.info())

# Clean data
df["PreviousMarks"] = df["PreviousMarks"].fillna(df["PreviousMarks"].mean())

# Add grade
df["grade"] = df["PreviousMarks"].map(lambda x: "A" if x > 80 else "B")

# Filter top students
print(df[df["PreviousMarks"] > 80])

# Group analysis
print(df.groupby("grade")["PreviousMarks"].mean())
print(df)