# Matplotlib — Data Visualization Library

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=flat-square&logo=python)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.x-orange?style=flat-square&logo=plotly)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

> A hands-on collection of Matplotlib scripts covering every essential chart type — from simple line graphs to multi-panel subplots. Each script is self-contained and ready to run.

---

## Preview

| Chart Type | Preview |
|------------|---------|
| Line Graph | ![Line Graph](Line%20Graph/line_graph.png) |
| Bar Chart | ![Bar Chart](Bar%20Chart/bar_chart.png) |
| Scatter Plot | ![Scatter Plot](Scatter%20Plot/scatter_plot.png) |
| Histogram | ![Histogram](Histogram/histogram.png) |
| Pie Chart | ![Pie Chart](Pie%20Chart/pie_chart.png) |
| Sub Plots | ![Sub Plots](Sub%20Plots/sub%20plot.png) |

---

## Directory Structure

```
matplotlib/
│
├── Line Graph/
│   ├── line_graph.py               # Basic line graph
│   ├── multiple_line_graph.py      # Multiple lines on one plot
│   ├── line_graph_with_markers.py  # Lines with data point markers
│   ├── line_graph_labels.py        # Axes labels and title styling
│   ├── line_chart_concepts.py      # Core concepts walkthrough
│   └── figure.py                   # Figure and axes object model
│
├── Bar Chart/
│   ├── bar_chart.py                # Vertical bar chart
│   ├── horizontal_bar_chart.py     # Horizontal bar chart (barh)
│   └── bar_chart_concepts.py       # Grouping, stacking, colors
│
├── Scatter Plot/
│   └── scatter_plot.py             # Scatter plot with custom styling
│
├── Histogram/
│   └── histogram.py                # Frequency distribution chart
│
├── Pie Chart/
│   └── pie_chart.py                # Pie chart with labels & explode
│
├── Sub Plots/
│   ├── sub_plots.py                # Basic subplot grid
│   ├── multiple_sub_plots.py       # Multiple subplots in one figure
│   └── object_oriented.py          # OO-style Figure/Axes API
│
├── numpy_matplotlib.py             # NumPy + Matplotlib integration
└── project.py                      # Combined project demo
```

---

## Chart Types Covered

| Chart | Script | Key Concepts |
|-------|--------|--------------|
| Line Graph | `line_graph.py` | `plt.plot()`, colors, linestyle |
| Multiple Lines | `multiple_line_graph.py` | legend, multiple series |
| Markers | `line_graph_with_markers.py` | `marker`, `markersize` |
| Bar Chart | `bar_chart.py` | `plt.bar()`, `plt.barh()` |
| Scatter Plot | `scatter_plot.py` | `plt.scatter()`, color maps |
| Histogram | `histogram.py` | `plt.hist()`, bins, density |
| Pie Chart | `pie_chart.py` | `plt.pie()`, explode, autopct |
| Sub Plots | `sub_plots.py` | `plt.subplot()`, grid layout |
| OO-Style | `object_oriented.py` | `fig, ax = plt.subplots()` |

---

## Quick Start

### Install

```bash
pip install matplotlib numpy
```

### Run any script

```bash
# Basic line graph
python "Line Graph/line_graph.py"

# Bar chart
python "Bar Chart/bar_chart.py"

# Scatter plot
python "Scatter Plot/scatter_plot.py"
```

### Minimal Example

```python
import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [10, 24, 36, 40, 55]

plt.plot(x, y, color='steelblue', linewidth=2, marker='o')
plt.title('Sample Line Graph')
plt.xlabel('X Axis')
plt.ylabel('Y Axis')
plt.grid(True, linestyle='--', alpha=0.5)
plt.show()
```

---

## Key Concepts Learned

- **Figure & Axes** — understanding the two-layer object model
- **Pyplot API** — quick functional plotting with `plt.*`
- **Object-Oriented API** — fine-grained control with `fig, ax`
- **Styling** — colors, line styles, markers, grid, fonts
- **Saving** — `plt.savefig()` to PNG/SVG/PDF
- **Subplots** — multi-panel layouts with `plt.subplot()` and `plt.subplots()`

---

## Dependencies

```
matplotlib
numpy
```

---

*Part of the Python Libraries Learning Collection*
