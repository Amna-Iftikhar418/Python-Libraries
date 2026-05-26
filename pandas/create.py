import pandas as pd

data = {
    "name": ["Ayesha", "Maryam", "Khadija"],
    "age": [12, 34, 23],
    "marks": [234, 332, 231]
}

df = pd.DataFrame(data)

print(df)

# CSV
df.to_csv("output.csv", index=False)

# Excel
# df.to_excel("output.xlsx", index=False) pip install openpyxl

# JSON
df.to_json("output.json")