# SIT112 - Trimester 3, 2026

**Student name:** **`HOANG QUOC ANH LE`**\
**Student ID:** **`226509416`**

## Note for the marker / professor

The code for each task is stored in its own resource folder.
**Please open each `*-resources` folder and look for the Jupyter Notebook file (`.ipynb`)** to find my code for that task. The notebook may be located directly in the folder or inside a sub-folder (for example `C1-resources/c1/C1.ipynb`).

### Which files are my own work?

| File | Author |
|---|---|
| `C1.ipynb` (the notebook **without** the word "Solution" in its name, e.g. `C1.ipynb`, `C2.ipynb`, ...) | **Written by me. This is my submission.** |
| `*-Solution.ipynb` (e.g. `C1-Solution.ipynb`) | Provided by the university. Not my work. |
| `*-directions.pdf`, `*-directions.pptx` | Task instructions provided by the university. |
| `avocado.csv`, `avocado-logo.png` and other dataset/resource files | Provided by the university. |

In short: **`C1.ipynb` is my own code. Any file with "Solution" in its name was supplied by the university.**

## Repository structure

| Folder | Task | My code is in |
|---|---|---|
| `C1-resources/` | C1 | `C1.ipynb` |
| `C2-resources/` | C2 | `.ipynb` file (without "Solution") |
| `P2-resources/` | P2 | `.ipynb` file (without "Solution") |
| `P3-resources/` | P3 | `.ipynb` file (without "Solution") |
| `P4-resources/` | P4 | `.ipynb` file (without "Solution") |
| `P5-resources/` | P5 | `.ipynb` file (without "Solution") |
| `P6-resources/` | P6 | `.ipynb` file (without "Solution") |
| `P7-resources/` | P7 | `.ipynb` file (without "Solution") |
| `P8-resources/` | P8 | `.ipynb` file (without "Solution") |
| `D1-resources/` | D1 | `.ipynb` file (without "Solution") |
| `HD1-resources/` | HD1 | `.ipynb` file (without "Solution") |

## Requirements

The notebooks use the following third-party libraries:

- pandas
- numpy
- ipython
- matplotlib
- seaborn

Install them with either of these options.

**Option 1: inside a notebook cell**

```python
%pip install pandas
%pip install numpy
%pip install ipython
%pip install matplotlib
%pip install seaborn
```

**Option 2: from the terminal**

```bash
pip install -r requirements.txt
```

The following modules are part of the Python standard library and do **not** need to be installed:
`csv`, `codecs`, `os`, `warnings`, `string`, `gc`.

### Imports used in the notebooks

```python
import csv
import codecs
import os
import warnings
import string
import gc
import seaborn as sns
import matplotlib.pyplot as plt
```

## How to open the notebooks

1. Open the resource folder of the task you want to mark.
2. Click the `.ipynb` file (my own file, not the "Solution" one). GitHub will display the notebook directly in the browser.
3. To run it locally, download the repository, install the requirements above, then run:

```bash
pip install jupyter
jupyter notebook
```

Then open the `.ipynb` file from the Jupyter interface.

Thank you for marking my work.
