# Seaborn — Statistical Data Visualization

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=flat-square&logo=python)
![Seaborn](https://img.shields.io/badge/Seaborn-0.12%2B-4C72B0?style=flat-square)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.x-orange?style=flat-square&logo=plotly)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

> A comprehensive collection of Seaborn scripts demonstrating statistical chart types — from scatter plots and histograms to heatmaps, violin plots, and beyond. Each script is focused, readable, and uses real or synthetic data.

---

## Preview

> *Seaborn produces publication-quality statistical graphics built on top of Matplotlib.*

| Chart | Description |
|-------|-------------|
| Scatter Plot | Relationship between two continuous variables |
| Line Plot | Trend over a continuous axis |
| Bar Plot | Categorical comparisons with confidence intervals |
| Histogram | Distribution of a single variable |
| Box Plot | Five-number summary with outlier detection |
| Violin Plot | Distribution shape + box plot combined |
| Count Plot | Frequency of categorical values |
| Heatmap | Matrix intensity / correlation visualization |

---

## Directory Structure

```
Seaborn/
│
├── scatterplot.py     # Scatter plot — relationships between variables
├── lineplot.py        # Line plot — trends over time or categories
├── barplot.py         # Bar plot — grouped means with confidence intervals
├── histogram.py       # Histogram — distribution of a single column
├── boxplot.py         # Box plot — median, IQR, and outliers
├── violinplot.py      # Violin plot — full distribution shape
├── countplot.py       # Count plot — frequency of categorical values
├── heatmap.py         # Heatmap — correlation matrix or tabular intensity
└── project.py         # Combined project: annotated heatmap with custom labels
```

---

## Script Reference

### Scatter Plot — `scatterplot.py`
```python
import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")
sns.scatterplot(data=tips, x="total_bill", y="tip", hue="sex", style="smoker")
plt.title("Tips by Total Bill")
plt.show()
```

---

### Heatmap — `heatmap.py`
```python
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np, pandas as pd

data = np.random.rand(10, 12)
df   = pd.DataFrame(data)

sns.heatmap(df, annot=True, cmap='viridis', fmt=".2f", linewidths=.2)
plt.title("Sample Heatmap")
plt.show()
```

---

### Violin Plot — `violinplot.py`
Shows the full probability density of data, combining box plot with kernel density.

---

### Box Plot — `boxplot.py`
Visualizes the five-number summary (min, Q1, median, Q3, max) and flags outliers.

---

### Count Plot — `countplot.py`
Counts the frequency of each unique value in a categorical column — like a bar chart for categories.

---

## Quick Start

### Install

```bash
pip install seaborn matplotlib numpy pandas
```

### Run any script

```bash
python scatterplot.py
python heatmap.py
python violinplot.py
```

---

## Seaborn vs Matplotlib

| Feature | Matplotlib | Seaborn |
|---------|-----------|---------|
| Level | Low-level | High-level |
| Default Style | Minimal | Beautiful defaults |
| Statistical Support | Manual | Built-in (CI, KDE, regression) |
| Data Format | Arrays | DataFrames preferred |
| Customization | Full control | Less verbose |

---

## Common Color Palettes

```python
sns.set_palette("viridis")    # Sequential
sns.set_palette("coolwarm")   # Diverging
sns.set_palette("Set2")       # Qualitative (categorical)
sns.set_palette("muted")      # Softer qualitative
```

---

## Key Seaborn Concepts

- **`hue`** — color-encode a third variable in scatter/line/bar plots
- **`style`** — vary marker style for a fourth variable
- **`FacetGrid`** — multi-panel plots conditioned on a variable
- **`pairplot`** — scatter matrix across all numeric columns
- **`regplot`** — scatter with linear regression line
- **`kdeplot`** — kernel density estimate (smooth histogram)

---

## Cheat Sheet

```python
import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset("iris")          # built-in dataset

# Distribution
sns.histplot(df["sepal_length"], kde=True)

# Relationship
sns.scatterplot(data=df, x="sepal_length", y="petal_length", hue="species")

# Categorical
sns.boxplot(data=df, x="species", y="sepal_width")
sns.violinplot(data=df, x="species", y="petal_length")

# Correlation
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")

plt.show()
```

---

## Dependencies

```
seaborn
matplotlib
numpy
pandas
```

---

*Part of the Python Libraries Learning Collection*
