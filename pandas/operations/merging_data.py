import pandas as pd

student_df = pd.DataFrame({
    "id": [1, 2, 3],
    "name": ["Ali", "Sara", "Ahmed"]
})

marks_df = pd.DataFrame({
    "id": [1, 2, 3],
    "marks": [85, 90, 78]
})

merged = pd.merge(student_df, marks_df, on="id")

print(merged)