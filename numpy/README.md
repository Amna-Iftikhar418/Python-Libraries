# NumPy — Numerical Computing with Python

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=flat-square&logo=python)
![NumPy](https://img.shields.io/badge/NumPy-1.24%2B-013243?style=flat-square&logo=numpy)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)
![Beginner Friendly](https://img.shields.io/badge/Level-Beginner-brightgreen?style=flat-square)

> A focused collection of NumPy scripts — from array fundamentals to practical mini projects. NumPy is the foundation of the Python data science stack: pandas, scikit-learn, TensorFlow, and PyTorch all build on top of it.

---

## Why NumPy?

```
Speed      →  Arrays stored in contiguous memory — 50–100× faster than Python lists
Simplicity →  Vectorized math without writing loops
Foundation →  pandas · scikit-learn · PyTorch · TensorFlow all depend on NumPy
```

---

## Directory Structure

```
numpy/
│
├── basis.py       # Complete NumPy fundamentals (arrays, indexing, math, stats)
├── project1.py    # Student Marks Analysis System
├── project4.py    # Image Pixel Manipulation
├── project5.py    # Dice Roll Simulator
└── project6.py    # Matrix Calculator
```

---

## Core Fundamentals — `basis.py`

| Topic | Key Functions |
|-------|--------------|
| Array Creation | `np.array()`, 0D / 1D / 2D / 3D |
| Array Properties | `.shape`, `.size`, `.ndim`, `.dtype` |
| Indexing | Positive, negative, multi-dimensional |
| Slicing | Row/column slices, step-based slicing |
| Special Arrays | `zeros()`, `ones()`, `eye()`, `arange()`, `linspace()` |
| Reshaping | `reshape()`, `flatten()`, `ravel()` |
| Math Operations | Element-wise `+`, `-`, `*`, `/`, broadcasting |
| Statistics | `mean()`, `sum()`, `max()`, `min()`, `std()` |
| Random | `rand()`, `randint()` |
| Copy vs View | `.copy()` vs `.view()` — memory behavior |
| Joining & Splitting | `concatenate()`, `array_split()` |
| Sorting | `np.sort()` |

---

## Mini Projects

### Project 1 — Student Marks Analysis

Analyzes an array of student marks to compute statistics and filter failing students.

```python
import numpy as np

marks = np.array([78, 45, 90, 33, 67, 89, 50])

print("Average:", np.mean(marks))       # 64.57
print("Highest:", np.max(marks))        # 90
print("Lowest:",  np.min(marks))        # 33
print("Failed:",  marks[marks < 40])    # [33]
```

---

### Project 4 — Image Pixel Manipulation

Simulates a 3×3 RGB image as a 3D NumPy array and demonstrates pixel-level data structure.

```python
import numpy as np

image = np.random.randint(0, 255, (3, 3, 3))  # height × width × RGB channels
print(image)
```

---

### Project 5 — Dice Roll Simulator

Simulates 10 dice rolls using NumPy's random module and computes the average outcome.

```python
import numpy as np

dice = np.random.randint(1, 7, 10)
print("Rolls:", dice)
print("Average:", np.mean(dice))
```

---

### Project 6 — Matrix Calculator

Performs element-wise addition and multiplication on 2×2 matrices.

```python
import numpy as np

a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])

print("Addition:\n",       a + b)
print("Multiplication:\n", a * b)
```

---

## Quick Start

### Install

```bash
pip install numpy
```

### Run

```bash
# Core fundamentals
python basis.py

# Mini projects
python project1.py
python project5.py
python project6.py
```

---

## NumPy Cheat Sheet

```python
import numpy as np

# --- Create ---
arr   = np.array([1, 2, 3])
zeros = np.zeros((3, 3))
ones  = np.ones((2, 4))
eye   = np.eye(3)                    # identity matrix
rng   = np.arange(0, 10, 2)         # [0 2 4 6 8]
space = np.linspace(0, 1, 5)        # 5 evenly spaced floats

# --- Shape ---
arr.shape                            # (3,)
arr.reshape(1, 3)                    # [[1 2 3]]
arr.flatten()                        # always a copy

# --- Index & Slice ---
arr[0]          # first element
arr[-1]         # last element
arr[1:3]        # slice
matrix[0, 1]    # row 0, col 1

# --- Math ---
a + b           # element-wise add
a @ b           # matrix multiplication
np.dot(a, b)    # dot product

# --- Stats ---
np.mean(arr), np.std(arr), np.sum(arr), np.max(arr), np.min(arr)

# --- Random ---
np.random.rand(3, 3)       # floats in [0, 1)
np.random.randint(1, 7, 5) # 5 integers in [1, 6]
```

---

## Learning Path

```
basis.py  →  project1.py  →  project5.py  →  project6.py  →  project4.py
(theory)      (stats)         (random)        (matrices)       (3D arrays)
```

---

## Dependencies

```
numpy
```

---

*Part of the Python Libraries Learning Collection*
