# Pandas — Data Analysis with Python

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=flat-square&logo=python)
![Pandas](https://img.shields.io/badge/Pandas-2.x-150458?style=flat-square&logo=pandas)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.x-orange?style=flat-square&logo=plotly)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

> A collection of self-contained Python scripts that demonstrate common **pandas** operations — organized by topic and ready to use as a quick reference or learning resource.

## Directory structure

```
.
├─ basics/               # Introductory data‑frame basics
│   ├─ read_data.py
│   ├─ dataframe_info.py
│   ├─ selecting_data.py
│   └─ filtering_data.py
├─ cleaning/             # Data‑cleaning helpers
│   ├─ handling_null_values.py
│   ├─ removing_duplicates.py
│   └─ changing_columns.py
├─ operations/           # Transformations and aggregations
│   ├─ sorting_data.py
│   ├─ grouping_data.py
│   ├─ aggregation_functions.py
│   └─ merging_data.py
├─ visualization/        # Simple chart examples
│   ├─ line_chart.py
│   └─ bar_chart.py
├─ export/               # Export utilities
│   └─ save_csv.py
├─ mini_projects/        # Small end‑to‑end analyses
│   └─ student_analysis.py
├─ numpy_with_pandas/    # Interop examples
│   └─ numpy_with_pandas.py
├─ main.py               # Demo script that runs a walkthrough on `students.csv`
├─ project.py            # Slightly more advanced workflow
└─ README.md              # **You are here**
```

## Quick start

1. **Install dependencies**
   ```bash
   pip install pandas matplotlib
   ```

2. **Run the demo**
   ```bash
   python main.py
   ```
   This script loads `students.csv` and prints a series of dataframe operations (head, tail, info, statistics, selections, filtering, and column creation).

3. **Explore individual topics**
   Each sub‑directory contains focused scripts. For example:
   ```bash
   python basics/read_data.py   # Load a CSV and display the first rows
   python cleaning/handling_null_values.py   # Demonstrate NaN handling
   python operations/grouping_data.py       # Group‑by examples
   python visualization/bar_chart.py        # Simple Matplotlib chart
   ```

## Adding your own data

Place any CSV file in the repository root and adjust the filename in the scripts (e.g., `students.csv`). The scripts are written to be easy to copy‑paste and modify.

## License

This collection is provided under the MIT License – feel free to reuse and adapt the examples for your own learning or projects.

