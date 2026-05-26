# Python Libraries — Data Science & Visualization

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=flat-square&logo=python)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas)
![Matplotlib](https://img.shields.io/badge/Matplotlib-orange?style=flat-square)
![Seaborn](https://img.shields.io/badge/Seaborn-4C72B0?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

> A complete, hands-on learning collection covering the core Python libraries for **data science** and **visualization** — from NumPy fundamentals to statistical graphics with Seaborn.

---

## Overview

This repository is organized as a modular learning path. Each folder is a self-contained library module with scripts, notebooks, projects, and its own README.

```
Python Libraries/
│
├── numpy/          # Numerical computing — arrays, math, stats
├── pandas/         # Data analysis — DataFrames, cleaning, aggregation
├── matplotlib/     # 2D visualization — charts, plots, figures
└── Seaborn/        # Statistical visualization — heatmaps, violin plots
```

---

## Learning Path

Follow this order to build a strong foundation before jumping to ML/DL:

```
NumPy  →  Pandas  →  Matplotlib  →  Seaborn
  ↑           ↑            ↑             ↑
Arrays    DataFrames    Plotting    Stats Viz
```

---

## Library Modules

### NumPy — Numerical Computing
[![NumPy README](https://img.shields.io/badge/README-NumPy-013243?style=flat-square&logo=numpy)](./numpy/README.md)

The backbone of scientific Python. Covers array creation, indexing, reshaping, math operations, statistics, and random simulation through hands-on mini projects.

**Highlights:**
- Array fundamentals — 0D to 3D arrays
- Statistical analysis — mean, std, max, min
- Mini projects — Student Marks, Dice Simulator, Matrix Calculator, Image Pixels

**[View NumPy README →](./numpy/README.md)**

---

### Pandas — Data Analysis
[![Pandas README](https://img.shields.io/badge/README-Pandas-150458?style=flat-square&logo=pandas)](./pandas/README.md)

Powerful tabular data manipulation. Covers DataFrames, data cleaning, filtering, grouping, aggregation, merging, and export — using a real student dataset.

**Highlights:**
- Data loading — CSV, JSON, Excel
- Cleaning — null handling, duplicates, type conversion
- Operations — sort, group-by, aggregation, merge/join
- Visualization — basic charts with Matplotlib integration

**[View Pandas README →](./pandas/README.md)**

---

### Matplotlib — Data Visualization
[![Matplotlib README](https://img.shields.io/badge/README-Matplotlib-orange?style=flat-square)](./matplotlib/README.md)

The foundational Python plotting library. Covers every major chart type using both the functional (`plt.*`) and object-oriented (`fig, ax`) APIs.

**Highlights:**

| Chart Type | Preview |
|------------|---------|
| Line Graph | ![Line Graph](./matplotlib/Line%20Graph/line_graph.png) |
| Bar Chart | ![Bar Chart](./matplotlib/Bar%20Chart/bar_chart.png) |
| Scatter Plot | ![Scatter Plot](./matplotlib/Scatter%20Plot/scatter_plot.png) |
| Histogram | ![Histogram](./matplotlib/Histogram/histogram.png) |
| Pie Chart | ![Pie Chart](./matplotlib/Pie%20Chart/pie_chart.png) |

**[View Matplotlib README →](./matplotlib/README.md)**

---

### Seaborn — Statistical Visualization
[![Seaborn README](https://img.shields.io/badge/README-Seaborn-4C72B0?style=flat-square)](./Seaborn/README.md)

High-level statistical graphics built on Matplotlib. Covers scatter, line, bar, histogram, box, violin, count, and heatmap plots with beautiful default styling.

**Highlights:**
- Statistical charts with confidence intervals
- Heatmaps for correlation matrices
- Violin + box plots for distribution analysis
- Built-in color palettes — `viridis`, `coolwarm`, `Set2`

**[View Seaborn README →](./Seaborn/README.md)**

---

## Quick Setup

### Install All Libraries

```bash
pip install numpy pandas matplotlib seaborn jupyter
```

---

## Tech Stack

| Library | Version | Purpose |
|---------|---------|---------|
| Python | 3.8+ | Core language |
| NumPy | 1.24+ | Numerical computing |
| Pandas | 2.x | Data manipulation |
| Matplotlib | 3.x | 2D plotting |
| Seaborn | 0.12+ | Statistical visualization |
| Jupyter | Latest | Interactive notebooks |

---

## Author

**Amna Iftikhar**

---

## License

This collection is open-source and free to use for educational purposes under the **MIT License**.
