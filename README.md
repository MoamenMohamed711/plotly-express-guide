# Plotly Express — A Complete Study Guide

> A single, ordered reference for **Plotly Express** (`plotly.express`, usually imported as `px`), built on the **London Houses** dataset.
> Every code cell in this notebook has been executed and every chart is rendered.

**Sources merged into this guide**
- GeeksforGeeks — [Using Plotly for Interactive Data Visualization in Python](https://www.geeksforgeeks.org/data-visualization/using-plotly-for-interactive-data-visualization-in-python/) (installation, `express` vs `graph_objects`, basic charts, range sliders, dropdowns/buttons, Dash)
- The *Plotly for Data Analysis* course notebook (dataset exploration, `pd.cut`, encoding, practices and the London property project)

## Repository Contents & Quick Start

| Path | Description |
|---|---|
| [`Plotly_Express_Study_Guide.ipynb`](Plotly_Express_Study_Guide.ipynb) | The study notebook — **interactive** charts (hover, zoom, dropdowns, animation) when opened in JupyterLab or VS Code |
| `README.md` | This file: the **same full guide** with every code cell, its output and every chart as an image |
| [`data/london_houses.csv`](data/london_houses.csv) | Dataset used throughout (1,000 London property listings, 17 columns) |
| [`dash_app.py`](dash_app.py) | The small Dash dashboard from Part 9 (`python dash_app.py`) |
| [`outputs/`](outputs) | Files exported in Part 8 — open [`london_property_scatter.html`](outputs/london_property_scatter.html) locally for a fully interactive chart |
| `images/` | PNG snapshots of every chart shown in this README |
| [`requirements.txt`](requirements.txt) | Python dependencies |

### Run it yourself

```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>

python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt

jupyter lab Plotly_Express_Study_Guide.ipynb
```

> **Notes**
> - Charts in this README are **static snapshots**. Interactive features (hover, zoom, legend clicks, animation play button, dropdown menus) work in the notebook, in VS Code, and in exported HTML files.
> - Static image export (`write_image`, and the PNG snapshots stored inside the notebook) needs `kaleido` and a Chrome/Chromium browser. If Chrome is missing run `plotly_get_chrome` once. Without it the notebook still works — it simply falls back to interactive-only output.
> - Developed with Plotly 7.x and pandas 3.x; recent Plotly 5/6 and pandas 2 versions work as well.

---

## Table of Contents

| # | Part | What you will learn |
|---|------|---------------------|
| 1 | [Introduction to Plotly](#part1) | What Plotly is, its three layers, installing, importing |
| 2 | [Plotly Express Fundamentals](#part2) | The `px` call pattern, data formats, loading and exploring the dataset |
| 3 | [Basic Charts](#part3) | Bar, line, scatter, pie, area, 3D scatter, heatmap, sunburst/treemap |
| 4 | [Distribution & Statistical Charts](#part4) | Histogram, box, violin, strip, ECDF, scatter matrix, correlation heatmap |
| 5 | [Interactive Features](#part5) | Color/size/symbol, hover, legends, facets, animation, trendlines, range slider, dropdowns & buttons |
| 6 | [Customizing Charts](#part6) | `update_layout`, `update_traces`, axes, templates, colors, annotations |
| 7 | [Express vs Graph Objects](#part7) | `go.Figure`, `add_trace`, subplots, secondary axis |
| 8 | [Exporting](#part8) | HTML, static images, JSON, `show()` config |
| 9 | [Dash — From Chart to Web App](#part9) | Minimal dashboard with a callback |
| 10 | [Practical Project](#part10) | London property analysis, solved and interpreted |
| 11 | [Cheat Sheet & Review](#part11) | Parameter table, chart chooser, pitfalls, review Q&A |

**How to use it:** read the explanation, run the cell, then change one parameter and run it again. Cells labelled **Practice** have a solution right below them — try first, then compare.

<a id="part1"></a>
# Part 1: Introduction to Plotly

## 1.1 What is Plotly?

**Plotly** is an open-source Python library for creating **interactive, publication-quality** charts. A Plotly chart is really a web page component (it renders with the JavaScript library *plotly.js*), so the viewer can:

- **Hover** over points to read exact values
- **Zoom** and **pan**
- **Show / hide** categories by clicking the legend
- **Select** regions, and **download** the chart as a PNG from the toolbar

### The three layers of the Plotly ecosystem

| Layer | Module | Level | Use it when |
|---|---|---|---|
| **Plotly Express** | `plotly.express` (`px`) | High-level, one function per chart | You have a DataFrame and want a good chart in 1–10 lines (**most of the time**) |
| **Graph Objects** | `plotly.graph_objects` (`go`) | Low-level, full control | You need custom multi-trace figures, dual axes, buttons, or fine-grained control |
| **Dash** | `dash` | Web-app framework | You want to turn charts into an interactive dashboard with widgets and callbacks |

> Every Plotly Express function **returns a `go.Figure`**, so you can start with `px` and then refine the figure with graph-object methods. Plotly Express is a *shortcut*, not a separate world.

## 1.2 Plotly vs. Matplotlib vs. Seaborn

| Library | Main focus | Typical output | Interactivity |
|---|---|---|---|
| Matplotlib | Flexible, low-level plotting | Static images | No (by default) |
| Seaborn | Statistical plots with simpler syntax | Static images | No |
| **Plotly** | Interactive, web-based visualizations | HTML / JS charts | **Yes, built in** |

## 1.3 Installing and importing

```bash
pip install plotly          # core library
pip install kaleido         # (optional) export static images: PNG, SVG, PDF
pip install statsmodels     # (optional) trendline="ols"
pip install dash            # (optional) dashboards, see Part 9
```


```python
# =====================================
# Import required libraries
# =====================================
import pandas as pd
import numpy as np
import plotly
import plotly.express as px          # high-level interface
import plotly.graph_objects as go    # low-level interface
import plotly.io as pio              # renderers, templates, export
from plotly.subplots import make_subplots

print("Plotly version :", plotly.__version__)
print("Pandas version :", pd.__version__)
```

    Plotly version : 7.2.0
    Pandas version : 3.0.5


### Renderer and global settings

A **renderer** decides *how* `fig.show()` displays a figure. The cell below picks `plotly_mimetype+png`:

- `plotly_mimetype` → the fully **interactive** chart (JupyterLab, VS Code, nteract)
- `+png` → also stores a **static PNG snapshot** inside the notebook so charts are visible everywhere (GitHub, nbviewer, PDF export)

If your environment cannot create PNGs (no `kaleido` / Chrome) the cell falls back to the interactive renderer only. Other renderers you may meet: `"browser"` (opens a browser tab), `"notebook"`, `"colab"`, `"vscode"`, `"png"`, `"svg"`.


```python
# =====================================
# Renderer + global defaults
# =====================================
try:
    pio.renderers.default = "plotly_mimetype+png"
    pio.defaults.default_width = 900      # size of the static PNG snapshots
    pio.defaults.default_height = 520
    pio.defaults.default_scale = 1.5
    pio.to_image(go.Figure(), format="png")          # test that static export works
except Exception as e:                                # kaleido / Chrome not available
    pio.renderers.default = "plotly_mimetype"
    print("Static export unavailable -> interactive only:", type(e).__name__)

pio.templates.default = "plotly_white"                # clean global look (see 6.4)
print("Renderer :", pio.renderers.default)
print("Template :", pio.templates.default)
```

    Renderer : plotly_mimetype+png
    Template : plotly_white


<a id="part2"></a>
# Part 2: Plotly Express Fundamentals

## 2.1 The one pattern to remember

Every Plotly Express chart follows the same recipe:

```python
fig = px.<chart_type>(data_frame, x=..., y=..., color=..., ...)
fig.show()
```

- `px.<chart_type>` → `scatter`, `line`, `bar`, `pie`, `histogram`, `box`, `violin`, `area`, `scatter_3d`, `density_heatmap`, `sunburst`, `treemap`, `imshow` …
- Arguments are mostly **column names** (strings) from the DataFrame.
- The function returns a **Figure** object — you can keep modifying it, show it, or save it.

## 2.2 Data formats: long-form vs wide-form

| Format | Shape | How Plotly Express reads it |
|---|---|---|
| **Long-form** ("tidy") | One row per observation, one column per variable | You map columns: `x="a", y="b", color="c"` (**preferred**) |
| **Wide-form** | One column per series | Plotly melts it for you; the series names become the legend |

Below, the same idea with a tiny wide-form table: each column becomes a bar series.


```python
# Wide-form data: every column is a series
wide = pd.DataFrame({
    "Quarter": ["Q1", "Q2", "Q3", "Q4"],
    "Apartments": [120, 135, 150, 170],
    "Houses": [80, 95, 90, 110],
}).set_index("Quarter")

fig = px.bar(wide, barmode="group", title="Wide-form data: each column becomes a series")
fig.show()
```


    
![png](images/chart_01.png)
    


## 2.3 Load the dataset

**Dataset:** `data/london_houses.csv` — 1,000 London property listings, 17 columns, **no missing values**.

### Why `encoding="latin1"`?

*Character encoding* is the rule for turning characters into bytes. If you read a file with the wrong rule, symbols appear broken (`Ã`, `�`). This file contains the pound sign **£** (in the column `Price (£)`), which is stored in a Latin-1 style encoding, so we read it with `encoding="latin1"`.

| Encoding | Description |
|---|---|
| **UTF-8** | Supports almost all languages and symbols. Default and most common. |
| **ASCII** | Basic English letters, digits and symbols only. |
| **Latin-1** | Latin characters and common European symbols (includes £). |
| **UTF-16** | Many languages, 2 or 4 bytes per character. |

```python
pd.read_csv("data.csv", encoding="utf-8")       # default, recommended
pd.read_csv("data.csv", encoding="latin1")      # this dataset
pd.read_csv("data.csv", encoding="utf-8-sig")   # UTF-8 with BOM (files saved by Excel)
```


```python
# =====================================
# Load the dataset
# =====================================
df = pd.read_csv("data/london_houses.csv", encoding="latin1")

print("Dataset shape:", df.shape)
display(df.head())
```

    Dataset shape: (1000, 17)



|    | Address              | Neighborhood   |   Bedrooms |   Bathrooms |   Square Meters |   Building Age | Garden   | Garage   |   Floors | Property Type   | Heating Type       | Balcony            | Interior Style   | View   | Materials         | Building Status   |   Price (£) |
|---:|:---------------------|:---------------|-----------:|------------:|----------------:|---------------:|:---------|:---------|---------:|:----------------|:-------------------|:-------------------|:-----------------|:-------|:------------------|:------------------|------------:|
|  0 | 78 Regent Street     | Notting Hill   |          2 |           3 |             179 |             72 | No       | No       |        3 | Semi-Detached   | Electric Heating   | High-level Balcony | Industrial       | Garden | Marble            | Renovated         |     2291200 |
|  1 | 198 Oxford Street    | Westminster    |          2 |           1 |             123 |             34 | Yes      | No       |        1 | Apartment       | Central Heating    | High-level Balcony | Industrial       | City   | Laminate Flooring | Old               |     1476000 |
|  2 | 18 Regent Street     | Soho           |          5 |           3 |             168 |             38 | No       | Yes      |        3 | Semi-Detached   | Central Heating    | No Balcony         | Industrial       | Street | Wood              | Renovated         |     1881600 |
|  3 | 39 Piccadilly Circus | Islington      |          5 |           1 |             237 |             53 | Yes      | Yes      |        1 | Apartment       | Underfloor Heating | No Balcony         | Classic          | Park   | Granite           | Renovated         |     1896000 |
|  4 | 116 Fleet Street     | Marylebone     |          4 |           1 |             127 |             23 | No       | Yes      |        2 | Semi-Detached   | Central Heating    | No Balcony         | Modern           | Park   | Wood              | Old               |     1524000 |


### Data dictionary

| Column | Type | Meaning |
|---|---|---|
| `Address` | text | Street address of the listing |
| `Neighborhood` | category (10) | Area of London (Chelsea, Soho, Camden …) |
| `Bedrooms`, `Bathrooms`, `Floors` | integer | Number of rooms / floors |
| `Square Meters` | integer | Property size (m²) |
| `Building Age` | integer | Age of the building in years |
| `Garden`, `Garage` | Yes / No | Has a garden / garage |
| `Property Type` | category (3) | Apartment, Semi-Detached, Detached House |
| `Heating Type` | category (4) | Electric, Central, Gas, Underfloor |
| `Balcony` | category (3) | No Balcony, Low-level, High-level |
| `Interior Style` | category (4) | Modern, Classic, Industrial, Minimalist |
| `View` | category (5) | City, Garden, Park, Sea, Street |
| `Materials` | category (4) | Wood, Marble, Granite, Laminate Flooring |
| `Building Status` | category (3) | New, Renovated, Old |
| `Price (£)` | integer | **Listing price — our main target variable** |

## 2.4 Explore the dataset

Always inspect the data **before** plotting: types, ranges, missing values.


```python
# Column types and non-null counts
df.info()
```

    <class 'pandas.DataFrame'>
    RangeIndex: 1000 entries, 0 to 999
    Data columns (total 17 columns):
     #   Column           Non-Null Count  Dtype
    ---  ------           --------------  -----
     0   Address          1000 non-null   str  
     1   Neighborhood     1000 non-null   str  
     2   Bedrooms         1000 non-null   int64
     3   Bathrooms        1000 non-null   int64
     4   Square Meters    1000 non-null   int64
     5   Building Age     1000 non-null   int64
     6   Garden           1000 non-null   str  
     7   Garage           1000 non-null   str  
     8   Floors           1000 non-null   int64
     9   Property Type    1000 non-null   str  
     10  Heating Type     1000 non-null   str  
     11  Balcony          1000 non-null   str  
     12  Interior Style   1000 non-null   str  
     13  View             1000 non-null   str  
     14  Materials        1000 non-null   str  
     15  Building Status  1000 non-null   str  
     16  Price (£)        1000 non-null   int64
    dtypes: int64(6), str(11)
    memory usage: 132.9 KB



```python
# Statistics of the numeric columns
df.describe()
```




|       |   Bedrooms |   Bathrooms |   Square Meters |   Building Age |      Floors |        Price (£) |
|:------|-----------:|------------:|----------------:|---------------:|------------:|-----------------:|
| count | 1000       | 1000        |       1000      |      1000      | 1000        |   1000           |
| mean  |    3.013   |    2.003    |        149.627  |        49.965  |    1.991    |      1.84081e+06 |
| std   |    1.39383 |    0.808483 |         58.0562 |        29.0709 |    0.821946 | 879348           |
| min   |    1       |    1        |         50      |         1      |    1        | 386666           |
| 25%   |    2       |    1        |         99      |        24      |    1        |      1.1614e+06  |
| 50%   |    3       |    2        |        148      |        50      |    2        |      1.722e+06   |
| 75%   |    4       |    3        |        201      |        76      |    3        |      2.3905e+06  |
| max   |    5       |    3        |        249      |        99      |    3        |      4.98e+06    |




```python
# Summary of the non-numeric (categorical / text) columns
df.describe(exclude="number")
```




|        | Address        | Neighborhood   | Garden   | Garage   | Property Type   | Heating Type     | Balcony    | Interior Style   | View   | Materials   | Building Status   |
|:-------|:---------------|:---------------|:---------|:---------|:----------------|:-----------------|:-----------|:-----------------|:-------|:------------|:------------------|
| count  | 1000           | 1000           | 1000     | 1000     | 1000            | 1000             | 1000       | 1000             | 1000   | 1000        | 1000              |
| unique | 770            | 10             | 2        | 2        | 3               | 4                | 3          | 4                | 5      | 4           | 3                 |
| top    | 91 King's Road | Kensington     | Yes      | Yes      | Detached House  | Electric Heating | No Balcony | Classic          | Sea    | Wood        | Renovated         |
| freq   | 4              | 114            | 512      | 501      | 349             | 266              | 340        | 263              | 210    | 264         | 341               |




```python
# Missing values and duplicated rows
print("Missing values :", int(df.isna().sum().sum()))
print("Duplicated rows:", int(df.duplicated().sum()))
```

    Missing values : 0
    Duplicated rows: 0


## 2.5 Create your first Plotly figure

A Plotly Express function returns a **Figure**. `fig.show()` displays it.


```python
# =====================================
# First interactive chart
# =====================================
fig = px.scatter(
    data_frame=df,
    x="Square Meters",
    y="Price (£)",
    title="Property Price vs. Property Size",
    labels={"Square Meters": "Property Size (m²)", "Price (£)": "Price (£)"},
)
fig.show()
```


    
![png](images/chart_02.png)
    


### Understanding the figure
- `data_frame` — the DataFrame (first positional argument, so `px.scatter(df, ...)` also works).
- `x`, `y` — columns mapped to the axes.
- `title` — the chart title.
- `labels` — dictionary that renames columns for axis titles, legend and hover text (`{"column": "Nice name"}`).
- `fig` — the resulting `go.Figure`.

**Try it:** hover over a point, drag a rectangle to zoom, double-click to reset.

### A Figure is just data + layout
Under the hood a figure is a nested dictionary: a list of **traces** (`fig.data`) and a **layout** (`fig.layout`). This is why the same figure can be tweaked later with `update_layout()` and `update_traces()` (Part 6).


```python
print("Type of fig      :", type(fig).__name__)
print("Number of traces :", len(fig.data))
print("Trace type       :", fig.data[0].type)
print("Points in trace  :", len(fig.data[0].x))
print("Layout title     :", fig.layout.title.text)
print("Top-level keys   :", list(fig.to_dict().keys()))
```

    Type of fig      : Figure
    Number of traces : 1
    Trace type       : scatter
    Points in trace  : 1000
    Layout title     : Property Price vs. Property Size
    Top-level keys   : ['data', 'layout']


## 2.6 Common parameters (shared by most `px` functions)

| Parameter | What it does | Example |
|---|---|---|
| `data_frame` | The DataFrame to plot | `px.scatter(df, ...)` |
| `x`, `y`, `z` | Columns for the axes | `x="Square Meters"` |
| `color` | Colors by a column (categorical → discrete colors, numeric → color scale) | `color="Property Type"` |
| `size` | Marker size from a numeric column | `size="Bedrooms"` |
| `symbol` | Marker shape from a categorical column | `symbol="Garden"` |
| `hover_name` | Bold title in the hover box | `hover_name="Address"` |
| `hover_data` | Extra columns in hover (list, or dict to format/hide) | `hover_data=["Bedrooms"]` |
| `facet_col`, `facet_row` | Split into small multiples | `facet_col="Property Type"` |
| `animation_frame` | Add a play button / slider over a column | `animation_frame="Building Status"` |
| `category_orders` | Fix the order of categories | `{"Property Type": ["Apartment", ...]}` |
| `color_discrete_map` / `color_discrete_sequence` | Custom colors for categories | see 6.5 |
| `color_continuous_scale` | Color scale for numeric `color` | `"Viridis"` |
| `labels` | Rename columns in the chart | `{"Price (£)": "Price"}` |
| `title`, `template`, `width`, `height` | Basic appearance | `template="plotly_dark"` |
| `opacity`, `log_x`, `log_y`, `range_x`, `range_y` | Transparency, log axes, fixed ranges | `log_y=True` |

### Practice 2
Create a scatter plot showing the relationship between `Building Age` and `Price (£)`.


```python
# Solution - Practice 2
fig = px.scatter(
    df,
    x="Building Age",
    y="Price (£)",
    title="Price vs. Building Age",
    labels={"Building Age": "Building Age (years)"},
)
fig.show()
```


    
![png](images/chart_03.png)
    


**Reading the result:** the points form a flat cloud — building age alone does **not** explain price in this dataset (correlation ≈ 0.03). Compare this with the size–price scatter above, which shows a clear upward pattern.

<a id="part3"></a>
# Part 3: Basic Charts

> **Golden rule:** Plotly Express does **not** aggregate for you (except in histograms and a few others). For *"average of …"* or *"count of …"* charts, summarize with `groupby` first, then plot the summary.

## 3.1 Bar chart — `px.bar`
Use a bar chart to **compare a numeric value across categories**.


```python
# =====================================
# Average property price by neighborhood (summary table first)
# =====================================
neighborhood_prices = (
    df.groupby("Neighborhood", as_index=False)["Price (£)"]
      .mean()
      .sort_values("Price (£)", ascending=False)
)
neighborhood_prices
```




|    | Neighborhood   |   Price (£) |
|---:|:---------------|------------:|
|  1 | Chelsea        | 2.45289e+06 |
|  9 | Westminster    | 2.29144e+06 |
|  4 | Kensington     | 2.28223e+06 |
|  6 | Notting Hill   | 1.95759e+06 |
|  5 | Marylebone     | 1.82498e+06 |
|  8 | Soho           | 1.78112e+06 |
|  0 | Camden         | 1.62633e+06 |
|  3 | Islington      | 1.50737e+06 |
|  7 | Shoreditch     | 1.33283e+06 |
|  2 | Greenwich      | 1.26941e+06 |




```python
fig = px.bar(
    neighborhood_prices,
    x="Neighborhood",
    y="Price (£)",
    color="Neighborhood",
    title="Average Property Price by Neighborhood",
)
fig.show()
```


    
![png](images/chart_04.png)
    


### Bar chart variations

| Option | Effect |
|---|---|
| `barmode="group"` | Bars side by side |
| `barmode="stack"` / `"relative"` | Bars stacked (default) |
| `orientation="h"` | Horizontal bars (swap `x` and `y`) |
| `text_auto=True` or `".2s"` | Print the value on each bar |
| `category_orders={...}` | Control the order of categories |


```python
# Grouped bars + horizontal bars with value labels
avg_type_status = df.groupby(["Property Type", "Building Status"], as_index=False)["Price (£)"].mean()

fig = px.bar(
    avg_type_status,
    x="Property Type",
    y="Price (£)",
    color="Building Status",
    barmode="group",
    text_auto=".2s",
    title="Average Price by Property Type and Building Status (grouped)",
)
fig.show()

fig = px.bar(
    neighborhood_prices.sort_values("Price (£)"),
    x="Price (£)",
    y="Neighborhood",
    orientation="h",
    text_auto=".3s",
    title="Average Price by Neighborhood (horizontal, sorted)",
)
fig.show()
```


    
![png](images/chart_05.png)
    



    
![png](images/chart_06.png)
    


> **Pitfall:** `px.bar(df, x="Neighborhood", y="Price (£)")` on the *raw* data draws **one segment per property stacked on top of each other**, not an average. Always aggregate first (as above) or use `px.histogram(..., histfunc="avg")`.

## 3.2 Line chart — `px.line`
Lines suit **ordered / continuous** x-values (time, age, size). The dataset has no date, so we use *building age*, which is naturally ordered.


```python
# Average price for every building age (an ordered x-axis)
age_price = df.groupby("Building Age", as_index=False)["Price (£)"].mean()

fig = px.line(
    age_price,
    x="Building Age",
    y="Price (£)",
    markers=True,
    title="Average Price by Building Age (years)",
)
fig.show()
```


    
![png](images/chart_07.png)
    



```python
# The original demo: line through properties sorted by size (shows the chart type, not a trend over time)
size_price = df.sort_values("Square Meters")

fig = px.line(
    size_price,
    x="Square Meters",
    y="Price (£)",
    title="Property Price Across Sorted Property Sizes",
    labels={"Square Meters": "Property Size (m²)"},
)
fig.show()
```


    
![png](images/chart_08.png)
    


**Note:** the second chart is jagged because many different houses share the same size; a line connects points in the order of the rows. Use `px.line` on **aggregated or naturally ordered** data, and `px.scatter` to look at raw observations. With several groups use `px.line(..., color="group")`.

## 3.3 Scatter plot — `px.scatter`
Use scatter plots to explore the **relationship between two numeric variables**. Add more variables with `color`, `size`, `symbol` and `hover_data`.


```python
fig = px.scatter(
    df,
    x="Square Meters",
    y="Price (£)",
    color="Property Type",
    title="Property Size vs. Price by Property Type",
    hover_data=["Neighborhood", "Bedrooms", "Bathrooms"],
)
fig.show()
```


    
![png](images/chart_09.png)
    


**Reading the result:** price rises with size for every type, and at the same size a *Detached House* is priced above an *Apartment* — the colors separate into layers.

## 3.4 Pie and donut chart — `px.pie`
Pie charts show **parts of a whole**. Keep the number of slices small. `hole=` turns the pie into a donut.


```python
property_counts = df["Property Type"].value_counts().reset_index()
property_counts
```




|    | Property Type   |   count |
|---:|:----------------|--------:|
|  0 | Detached House  |     349 |
|  1 | Semi-Detached   |     345 |
|  2 | Apartment       |     306 |




```python
fig = px.pie(
    property_counts,
    names="Property Type",
    values="count",
    title="Distribution of Property Types",
    hole=0.45,          # 0 = pie, > 0 = donut
)
fig.update_traces(textinfo="percent+label")
fig.show()
```


    
![png](images/chart_10.png)
    


## 3.5 Area chart — `px.area`
Area charts fill the space under a line. Like lines, they need an **ordered x-axis**. Here we group buildings into age brackets with `pd.cut()`.

### `pd.cut()` — turn numbers into categories

```python
pd.cut(data, bins, labels)
```

| Argument | Meaning |
|---|---|
| `data` | The numeric column to split |
| `bins` | Boundaries of the intervals (`np.inf` = no upper limit) |
| `labels` | Name of each interval |
| `right=True` (default) | Each interval **includes its right edge**, excludes its left edge |

Common uses: age groups, price levels, customer spending bands.


```python
# =====================================
# Group buildings into age brackets
# =====================================
df["Building Age Group"] = pd.cut(
    df["Building Age"],
    bins=[0, 20, 40, 60, 80, np.inf],       # np.inf = infinity
    labels=["0-20", "21-40", "41-60", "61-80", "80+"],
)

age_summary = (
    df.groupby("Building Age Group", observed=False)["Price (£)"]
      .mean()
      .reset_index()
)
age_summary
```




|    | Building Age Group   |   Price (£) |
|---:|:---------------------|------------:|
|  0 | 0-20                 | 1.84965e+06 |
|  1 | 21-40                | 1.76932e+06 |
|  2 | 41-60                | 1.79298e+06 |
|  3 | 61-80                | 1.94614e+06 |
|  4 | 80+                  | 1.82881e+06 |




```python
fig = px.area(
    age_summary,
    x="Building Age Group",
    y="Price (£)",
    markers=True,
    title="Average Property Price by Building Age Group",
)
fig.show()
```


    
![png](images/chart_11.png)
    


## 3.6 3D scatter plot — `px.scatter_3d`
Adds a third axis `z`. You can rotate, zoom and pan the cube with the mouse. Use it sparingly — it is spectacular but harder to read than 2D charts with `color` / `size`.


```python
fig = px.scatter_3d(
    df,
    x="Square Meters",
    y="Building Age",
    z="Price (£)",
    color="Property Type",
    opacity=0.7,
    title="Size, Age and Price in 3D",
)
fig.update_traces(marker_size=3)
fig.update_layout(height=650, margin=dict(l=0, r=0, t=60, b=0))
fig.show()
```


    
![png](images/chart_12.png)
    


## 3.7 Heatmaps — `px.density_heatmap`
A heatmap colors the cells of a grid by a value. With `histfunc="avg"` and `z=` it shows an **average per cell** — a compact way to compare two categorical variables.


```python
fig = px.density_heatmap(
    df,
    x="Neighborhood",
    y="Property Type",
    z="Price (£)",
    histfunc="avg",
    text_auto=".2s",
    color_continuous_scale="Viridis",
    title="Average Price: Neighborhood × Property Type",
)
fig.show()
```


    
![png](images/chart_13.png)
    


## 3.8 Hierarchies — `px.sunburst` and `px.treemap`
Both show **nested categories** (`path=[outer, ..., inner]`), with area / angle proportional to `values`.


```python
fig = px.sunburst(
    df,
    path=["Neighborhood", "Property Type"],
    values="Price (£)",
    color="Price (£)",
    color_continuous_scale="Blues",
    title="Total listed value: Neighborhood → Property Type (sunburst)",
)
fig.update_layout(width=700, height=700)
fig.show()
```


    
![png](images/chart_14.png)
    



```python
fig = px.treemap(
    df,
    path=[px.Constant("London"), "Neighborhood", "Property Type"],
    values="Price (£)",
    color="Price (£)",
    color_continuous_scale="Teal",
    title="Total listed value: London → Neighborhood → Property Type (treemap)",
    height=600,
)
fig.show()
```


    
![png](images/chart_15.png)
    


### Practice 3
Create a bar chart showing the **number of properties in each neighborhood**.

**Expected output:** neighborhoods on the x-axis, counts on the y-axis.


```python
# Solution - Practice 3
neigh_counts = df["Neighborhood"].value_counts().reset_index()   # columns: Neighborhood, count

fig = px.bar(
    neigh_counts,
    x="Neighborhood",
    y="count",
    text_auto=True,
    title="Number of Properties per Neighborhood",
    labels={"count": "Number of properties"},
)
fig.show()
```


    
![png](images/chart_16.png)
    


### Which chart for which question?

| Question | Chart | Function |
|---|---|---|
| Compare a value across categories | Bar | `px.bar` |
| Relationship between two numeric variables | Scatter | `px.scatter` |
| Change over an ordered axis (time, age) | Line / Area | `px.line`, `px.area` |
| Share of a whole | Pie / Donut / Treemap | `px.pie`, `px.treemap` |
| Shape of one numeric variable | Histogram | `px.histogram` |
| Compare distributions between groups | Box / Violin | `px.box`, `px.violin` |
| Two categories vs. a value | Heatmap | `px.density_heatmap`, `px.imshow` |
| Three numeric variables | 3D scatter / bubble | `px.scatter_3d`, `px.scatter(size=...)` |

<a id="part4"></a>
# Part 4: Distribution & Statistical Charts

These charts reveal the **spread, shape and outliers** of numeric data.

## 4.1 Histogram — `px.histogram`
A histogram groups values into **bins** and counts them. Unlike `px.bar`, it **aggregates for you**.

| Parameter | Effect |
|---|---|
| `nbins` | Number of bins |
| `histnorm` | `"percent"`, `"probability"`, `"density"` instead of counts |
| `histfunc` | `"count"` (default), `"sum"`, `"avg"`, `"min"`, `"max"` |
| `marginal` | Small extra plot on top: `"rug"`, `"box"`, `"violin"` |
| `color` + `barmode="overlay"` | Compare several groups |


```python
fig = px.histogram(
    df,
    x="Price (£)",
    nbins=30,
    marginal="box",
    title="Distribution of Property Prices",
)
fig.show()
```


    
![png](images/chart_17.png)
    



```python
# Compare groups with overlaid, normalized histograms
fig = px.histogram(
    df,
    x="Price (£)",
    color="Property Type",
    nbins=30,
    barmode="overlay",
    opacity=0.6,
    histnorm="percent",
    title="Price Distribution by Property Type (overlay, % of group)",
)
fig.show()
```


    
![png](images/chart_18.png)
    



```python
# histfunc="avg": the histogram can compute averages by itself (no groupby needed)
fig = px.histogram(
    df,
    x="Neighborhood",
    y="Price (£)",
    histfunc="avg",
    category_orders={"Neighborhood": neighborhood_prices["Neighborhood"].tolist()},
    title="Average Price by Neighborhood using px.histogram(histfunc='avg')",
)
fig.update_layout(yaxis_title="Average price (£)")
fig.show()
```


    
![png](images/chart_19.png)
    


**Reading the result:** prices are right-skewed — most properties are between about £1.2M and £2.4M, with a long tail up to about £5M.

## 4.2 Box plot — `px.box`
A box shows the **median**, the **quartiles** (Q1–Q3 box), the **whiskers** and **outliers**. It is the best chart for comparing a distribution across groups.

- Box = middle 50% of values; line inside = median
- `points="all"` shows every observation next to the box


```python
fig = px.box(
    df,
    x="Property Type",
    y="Price (£)",
    color="Property Type",
    title="Property Price Distribution by Property Type",
)
fig.show()
```


    
![png](images/chart_20.png)
    


## 4.3 Violin plot — `px.violin`
A violin combines a box plot with a **density curve**: the wider the shape, the more observations at that value. Use `box=True` to draw the box inside.


```python
fig = px.violin(
    df,
    x="Property Type",
    y="Building Age",
    color="Property Type",
    box=True,
    title="Building Age Distribution by Property Type",
)
fig.update_traces(spanmode="hard")     # do not extend the density beyond the real min / max
fig.show()
```


    
![png](images/chart_21.png)
    


## 4.4 Strip plot and ECDF
- `px.strip` — every observation as a dot, jittered; good for small / medium data.
- `px.ecdf` — cumulative distribution: *"what share of properties cost less than £X?"*


```python
fig = px.strip(
    df,
    x="Building Status",
    y="Price (£)",
    color="Building Status",
    title="Every property by Building Status (strip plot)",
)
fig.show()
```


    
![png](images/chart_22.png)
    



```python
fig = px.ecdf(
    df,
    x="Price (£)",
    color="Property Type",
    title="Cumulative share of properties below a price",
)
fig.update_layout(yaxis_title="Share of properties")
fig.show()
```


    
![png](images/chart_23.png)
    


## 4.5 Relationships between many variables

- `px.scatter_matrix` — a grid of scatter plots for every pair of the chosen columns.
- `px.imshow` on a correlation matrix — one color grid; values near **+1 / −1** mean strong relationships, near **0** none.


```python
fig = px.scatter_matrix(
    df,
    dimensions=["Square Meters", "Building Age", "Bedrooms", "Price (£)"],
    color="Property Type",
    title="Scatter matrix of key numeric variables",
)
fig.update_traces(diagonal_visible=False, marker_size=3)
fig.update_layout(width=900, height=800)
fig.show()
```


    
![png](images/chart_24.png)
    



```python
corr = df.corr(numeric_only=True)

fig = px.imshow(
    corr,
    text_auto=".2f",
    color_continuous_scale="RdBu_r",
    zmin=-1, zmax=1,
    title="Correlation matrix of numeric columns",
)
fig.update_layout(width=700, height=650)
fig.show()
```


    
![png](images/chart_25.png)
    


**Reading the result:** `Square Meters` has by far the strongest relationship with `Price (£)` (≈ 0.79). Bedrooms, bathrooms, floors and building age are almost uncorrelated with price, so size is not hidden behind those columns — location and property type must explain the rest (see Part 10).

### Practice 4
Create a box plot comparing `Price (£)` across `Neighborhood`.


```python
# Solution - Practice 4 (neighborhoods ordered by median price)
order = df.groupby("Neighborhood")["Price (£)"].median().sort_values(ascending=False).index.tolist()

fig = px.box(
    df,
    x="Neighborhood",
    y="Price (£)",
    color="Neighborhood",
    category_orders={"Neighborhood": order},
    title="Price Distribution by Neighborhood (ordered by median)",
)
fig.update_layout(showlegend=False)
fig.show()
```


    
![png](images/chart_26.png)
    


<a id="part5"></a>
# Part 5: Interactive Features

Interactivity is Plotly's main strength. In a live notebook (JupyterLab / VS Code) try **hovering, zooming, panning and clicking the legend**. In a static viewer such as GitHub you see a snapshot of each chart.

## 5.1 Color, size and symbol
Map extra columns to visual properties to read more dimensions in one chart.

| Visual property | Best for |
|---|---|
| `color` | Category (discrete) or number (continuous scale) |
| `size` | A numeric column (bubble chart) |
| `symbol` | A category with few levels |


```python
fig = px.scatter(
    df,
    x="Square Meters",
    y="Price (£)",
    color="Property Type",
    size="Bedrooms",
    size_max=12,
    symbol="Garden",
    hover_name="Neighborhood",
    hover_data=["Bathrooms", "Building Age", "Garage"],
    opacity=0.75,
    title="Size vs. Price: color = type, size = bedrooms, symbol = garden",
)
fig.show()
```


    
![png](images/chart_27.png)
    


## 5.2 Hover information
- `hover_name` — the **bold title** of the tooltip.
- `hover_data` — additional fields. A **list** adds columns; a **dict** controls format or hides a column: `{"Price (£)": ":,.0f", "Bedrooms": False}`.


```python
fig = px.scatter(
    df,
    x="Building Age",
    y="Price (£)",
    color="Building Status",
    hover_name="Address",
    hover_data={
        "Neighborhood": True,
        "Property Type": True,
        "Square Meters": True,
        "Price (£)": ":,.0f",      # thousands separator
        "Building Age": False,     # hide
    },
    title="Price vs. Building Age with custom hover details",
)
fig.show()
```


    
![png](images/chart_28.png)
    


## 5.3 Interactive legends
- **Click** a legend item → hide / show that category.
- **Double-click** a legend item → isolate it (hide everything else); double-click again to restore.

This works automatically whenever you use `color=` on a categorical column.


```python
fig = px.scatter(
    df,
    x="Square Meters",
    y="Price (£)",
    color="Heating Type",
    title="Property Prices by Heating Type (click the legend!)",
)
fig.show()
```


    
![png](images/chart_29.png)
    


## 5.4 Faceting (small multiples)
`facet_col` / `facet_row` split one chart into **side-by-side panels**, one per category. `facet_col_wrap` wraps columns onto several rows.


```python
fig = px.scatter(
    df,
    x="Square Meters",
    y="Price (£)",
    color="Building Status",
    symbol="Garden",
    facet_col="Property Type",
    title="Size vs. Price by Property Type, Building Status and Garden",
)
fig.update_layout(width=1000)
fig.show()
```


    
![png](images/chart_30.png)
    



```python
fig = px.histogram(
    df,
    x="Price (£)",
    facet_col="Neighborhood",
    facet_col_wrap=5,
    nbins=15,
    height=520,
    title="Price distribution in each neighborhood (facet_col_wrap=5)",
)
fig.for_each_annotation(lambda a: a.update(text=a.text.split("=")[-1]))   # shorten panel titles
fig.update_layout(width=1000)
fig.show()
```


    
![png](images/chart_31.png)
    


## 5.5 Animation
`animation_frame` adds a **play button and a slider**; each value of the column becomes a frame. `animation_group` keeps the same object linked between frames so points move smoothly. Fix `range_x` / `range_y` so the axes do not jump.

> In a static snapshot you see only the first frame — run the cell in a live notebook and press ▶.


```python
fig = px.scatter(
    df,
    x="Square Meters",
    y="Price (£)",
    color="Property Type",
    animation_frame="Building Age Group",
    animation_group="Address",
    hover_name="Address",
    range_x=[df["Square Meters"].min() - 5, df["Square Meters"].max() + 5],
    range_y=[0, df["Price (£)"].max() * 1.05],
    category_orders={"Building Age Group": ["0-20", "21-40", "41-60", "61-80", "80+"]},
    title="Property Size vs. Price across Building Age Groups (press play)",
)
fig.show()
```


    
![png](images/chart_32.png)
    


## 5.6 Trendlines
`trendline="ols"` (ordinary least squares line) or `"lowess"` (smooth curve) adds a fitted line per group. Requires `statsmodels`.
`px.get_trendline_results(fig)` returns the fitted models.


```python
fig = px.scatter(
    df,
    x="Square Meters",
    y="Price (£)",
    color="Property Type",
    trendline="ols",
    opacity=0.5,
    title="Price vs. Size with an OLS trendline per property type",
)
fig.show()

# Fitted models: slope = extra £ per additional m²
results = px.get_trendline_results(fig)
for _, row in results.iterrows():
    model = row["px_fit_results"]
    print(f"{row['Property Type']:<15} slope = £{model.params[1]:,.0f} per m²   R² = {model.rsquared:.2f}")
```


    
![png](images/chart_33.png)
    


    Semi-Detached   slope = £12,230 per m²   R² = 0.74
    Apartment       slope = £9,483 per m²   R² = 0.73
    Detached House  slope = £14,361 per m²   R² = 0.72


## 5.7 Range slider and range selector buttons
Useful for **time series**: a mini-map below the chart lets you drag a window, and buttons jump to preset periods.

- `fig.update_xaxes(rangeslider_visible=True)` — the slider.
- `rangeselector=dict(buttons=[...])` — quick buttons (`step="month"`, `"year"`, `"all"` …; they need **date** axes).

Our housing data has no dates, so this example uses Plotly's built-in sample dataset `px.data.stocks()` (daily share prices).


```python
stocks = px.data.stocks()
stocks["date"] = pd.to_datetime(stocks["date"])
display(stocks.head(3))

fig = px.line(stocks, x="date", y=["GOOG", "AAPL", "AMZN", "MSFT"], title="Stock prices with range slider and selector")

fig.update_xaxes(
    rangeslider_visible=True,
    rangeselector=dict(
        buttons=[
            dict(count=1, label="1m", step="month", stepmode="backward"),
            dict(count=6, label="6m", step="month", stepmode="backward"),
            dict(count=1, label="1y", step="year", stepmode="backward"),
            dict(step="all", label="All"),
        ]
    ),
)
fig.update_layout(legend_title_text="Ticker", yaxis_title="Normalized price")
fig.show()
```


|    | date       |    GOOG |    AAPL |    AMZN |       FB |    NFLX |    MSFT |
|---:|:-----------|--------:|--------:|--------:|---------:|--------:|--------:|
|  0 | 2018-01-01 | 1       | 1       | 1       | 1        | 1       | 1       |
|  1 | 2018-01-08 | 1.01817 | 1.01194 | 1.06188 | 0.959968 | 1.05353 | 1.01599 |
|  2 | 2018-01-15 | 1.03201 | 1.01977 | 1.05324 | 0.970243 | 1.04986 | 1.02052 |



    
![png](images/chart_34.png)
    


For a **numeric** x-axis (like size or age) the slider still works — only the date buttons do not:


```python
fig = px.line(age_price, x="Building Age", y="Price (£)", title="Average price by building age with a range slider")
fig.update_xaxes(rangeslider_visible=True)
fig.show()
```


    
![png](images/chart_35.png)
    


## 5.8 Dropdown menus and buttons (`updatemenus`)
Menus let the viewer **change the chart without code**. You add them with `fig.update_layout(updatemenus=[...])`; each button has a `label`, a `method` and `args`.

| `method` | What it changes | `args` |
|---|---|---|
| `"restyle"` | **Data / trace** properties (e.g. which `y`, `visible`, color) | `[{property: [values]}, [trace indices]]` |
| `"relayout"` | **Layout** properties (title, axis type, template …) | `[{layout_property: value}]` |
| `"update"` | **Both** data and layout in one click | `[{trace changes}, {layout changes}]` |
| `"animate"` | Starts / stops an animation (frames) | `[None, {frame settings}]` |

**Example 1 — a dropdown that swaps the variable on the x-axis** (`restyle` + axis title via `update`).


```python
x_options = ["Square Meters", "Building Age", "Bedrooms", "Bathrooms", "Floors"]

fig = go.Figure(
    go.Scatter(
        x=df[x_options[0]],
        y=df["Price (£)"],
        mode="markers",
        marker=dict(size=6, opacity=0.6),
        text=df["Address"],
        hovertemplate="%{text}<br>x: %{x}<br>Price: £%{y:,.0f}<extra></extra>",
    )
)

buttons = [
    dict(
        label=col,
        method="update",                                   # change data AND layout
        args=[{"x": [df[col]]}, {"xaxis.title.text": col}],
    )
    for col in x_options
]

fig.update_layout(
    title="Dropdown: choose the variable plotted against price",
    xaxis_title=x_options[0],
    yaxis_title="Price (£)",
    updatemenus=[dict(buttons=buttons, direction="down", x=0.0, y=1.13, xanchor="left")],
    margin=dict(t=110),
)
fig.show()
```


    
![png](images/chart_36.png)
    


**Example 2 — buttons that show / hide traces and change the axis scale** (`restyle` for visibility, `relayout` for the log scale).


```python
fig = px.scatter(
    df, x="Square Meters", y="Price (£)", color="Property Type",
    title="Buttons: filter a property type or switch to a log y-axis",
)

types = [t.name for t in fig.data]            # trace names, one per property type
n = len(types)

filter_buttons = [dict(label="All", method="restyle", args=[{"visible": [True] * n}])]
for i, t in enumerate(types):
    visible = [j == i for j in range(n)]
    filter_buttons.append(dict(label=t, method="restyle", args=[{"visible": visible}]))

scale_buttons = [
    dict(label="Linear y", method="relayout", args=[{"yaxis.type": "linear"}]),
    dict(label="Log y",    method="relayout", args=[{"yaxis.type": "log"}]),
]

fig.update_layout(
    updatemenus=[
        dict(type="buttons", direction="right", buttons=filter_buttons, x=0.0, y=1.15, xanchor="left"),
        dict(type="buttons", direction="right", buttons=scale_buttons,  x=1.0, y=1.15, xanchor="right"),
    ],
    margin=dict(t=120),
)
fig.show()
```


    
![png](images/chart_37.png)
    


> Menus run **inside the browser**, so they work in a live notebook and in exported HTML files (Part 8), but not in a static PNG.

### Practice 5
Create a scatter plot with `Square Meters` on x, `Price (£)` on y, `Property Type` as color and `Address` as hover name.


```python
# Solution - Practice 5
fig = px.scatter(
    df,
    x="Square Meters",
    y="Price (£)",
    color="Property Type",
    hover_name="Address",
    title="Hover over a point to see its address",
)
fig.show()
```


    
![png](images/chart_38.png)
    


<a id="part6"></a>
# Part 6: Customizing Plotly Charts

A `px` call gives you a good default. To polish it, modify the returned figure:

| Method | Changes |
|---|---|
| `fig.update_layout(...)` | The **whole figure**: title, size, margins, legend, fonts, template |
| `fig.update_traces(...)` | The **data series** (markers, lines, bars, text, hover template) |
| `fig.update_xaxes(...)` / `fig.update_yaxes(...)` | **Axes**: titles, ticks, range, grid, scale |
| `fig.add_hline / add_vline / add_annotation / add_shape` | **Extra** lines, notes and shapes |

Every method accepts either keyword arguments or a dictionary, and **nested properties** can be written with underscores (`marker_size=8`) or `dict(...)`.

## 6.1 Layout — `update_layout()`


```python
fig = px.bar(
    df.groupby(["Neighborhood", "Property Type"], as_index=False)["Price (£)"].mean(),
    x="Neighborhood",
    y="Price (£)",
    color="Property Type",
    barmode="group",
    title="Average Price per Neighborhood and Property Type",
)

fig.update_layout(
    title_x=0.5,                       # center the title
    width=1000,
    height=550,
    template="plotly_dark",            # theme (see 6.4)
    legend_title_text="Type",
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    xaxis_title="Neighborhood",
    yaxis_title="Average price (£)",
    font=dict(size=13),
    margin=dict(l=40, r=20, t=90, b=40),
)
fig.show()
```


    
![png](images/chart_39.png)
    


## 6.2 Traces — `update_traces()`
A **trace** is one data series. `update_traces()` changes all traces, or only some with `selector=`.


```python
fig = px.scatter(
    df, x="Square Meters", y="Price (£)", color="Property Type",
    title="Customized scatter: marker size, opacity and outline",
)

# all traces
fig.update_traces(marker=dict(size=9, opacity=0.65, line=dict(width=0.5, color="white")))

# only the trace named "Detached House"
fig.update_traces(marker=dict(size=11, symbol="diamond"), selector=dict(name="Detached House"))
fig.show()
```


    
![png](images/chart_40.png)
    


### Custom hover text with `hovertemplate`
`%{x}`, `%{y}` and `%{customdata[i]}` insert values; `<extra></extra>` removes the secondary box.


```python
fig = px.scatter(
    df, x="Square Meters", y="Price (£)", color="Property Type",
    custom_data=["Address", "Neighborhood"],
    title="Custom hover with hovertemplate",
)
fig.update_traces(
    hovertemplate="<b>%{customdata[0]}</b><br>%{customdata[1]}<br>%{x} m² — £%{y:,.0f}<extra></extra>"
)
fig.show()
```


    
![png](images/chart_41.png)
    


## 6.3 Axes — `update_xaxes()` / `update_yaxes()`
Common options: `title`, `tickprefix`, `ticksuffix`, `tickformat`, `range`, `type` (`"log"`), `showgrid`, `dtick`, `tickangle`.


```python
fig = px.scatter(df, x="Building Age", y="Price (£)", title="Price vs. Building Age (formatted axes)")

fig.update_xaxes(
    title="Building age (years)",
    showgrid=True,
    dtick=10,                 # a tick every 10 years
    range=[0, 100],
)
fig.update_yaxes(
    title="Property price",
    tickprefix="£",
    tickformat=",.0f",        # 2,500,000
)
fig.show()
```


    
![png](images/chart_42.png)
    


## 6.4 Templates (themes)
A **template** sets fonts, colors and grid styles for the whole figure. Set it per figure with `template="..."` or globally with `pio.templates.default = "..."`.


```python
print(list(pio.templates))
```

    ['ggplot2', 'seaborn', 'simple_white', 'plotly', 'plotly_white', 'plotly_dark', 'presentation', 'xgridoff', 'ygridoff', 'gridon', 'none']



```python
# Same chart, different templates
for name in ["plotly", "ggplot2", "seaborn", "simple_white", "plotly_dark"]:
    fig = px.box(df, x="Property Type", y="Price (£)", template=name, title=f'template="{name}"')
    fig.update_layout(height=350)
    fig.show()
```


    
![png](images/chart_43.png)
    



    
![png](images/chart_44.png)
    



    
![png](images/chart_45.png)
    



    
![png](images/chart_46.png)
    



    
![png](images/chart_47.png)
    


## 6.5 Colors

| Goal | Parameter | Example |
|---|---|---|
| Pick a **palette** for categories | `color_discrete_sequence` | `px.colors.qualitative.Set2` |
| Assign **specific color to each category** | `color_discrete_map` | `{"Apartment": "#636EFA"}` |
| Color scale for **numeric** `color` | `color_continuous_scale` | `"Viridis"`, `"RdBu"`, `"Blues"` |
| Center a diverging scale | `color_continuous_midpoint` | `0` |

Browse the built-in palettes with `px.colors.qualitative.swatches()` and `px.colors.sequential.swatches_continuous()`.


```python
px.colors.qualitative.swatches()
```


    
![png](images/chart_48.png)
    



```python
fig = px.scatter(
    df, x="Square Meters", y="Price (£)", color="Property Type",
    color_discrete_map={"Apartment": "#2A9D8F", "Semi-Detached": "#E9C46A", "Detached House": "#E76F51"},
    title="Explicit color for each category (color_discrete_map)",
)
fig.show()

fig = px.scatter(
    df, x="Square Meters", y="Price (£)", color="Building Age",
    color_continuous_scale="Viridis",
    title="Numeric color with a continuous scale",
)
fig.show()
```


    
![png](images/chart_49.png)
    



    
![png](images/chart_50.png)
    


## 6.6 Reference lines, annotations and text
`add_hline()` / `add_vline()` draw reference lines; `add_annotation()` writes a note at data coordinates.


```python
mean_price = df["Price (£)"].mean()
max_row = df.loc[df["Price (£)"].idxmax()]

fig = px.scatter(df, x="Square Meters", y="Price (£)", opacity=0.5, title="Reference line and annotation")

fig.add_hline(
    y=mean_price, line_dash="dash", line_color="red",
    annotation_text=f"Mean price £{mean_price:,.0f}", annotation_position="top right",
)
fig.add_annotation(
    x=max_row["Square Meters"], y=max_row["Price (£)"],
    text="Most expensive listing", showarrow=True, arrowhead=2, ax=-60, ay=-30,
)
fig.show()
```


    
![png](images/chart_51.png)
    


<a id="part7"></a>
# Part 7: Plotly Express vs. Graph Objects

`plotly.graph_objects` (`go`) is the **engine** under `px`. Learn just enough of it to go beyond what `px` offers.

| | `plotly.express` | `plotly.graph_objects` |
|---|---|---|
| Code length | Short | Longer |
| Input | DataFrame + column names | Arrays / Series you pass yourself |
| Automatic legend / colors / facets | **Yes** | You build them |
| Multiple chart types in one figure, secondary axis, custom subplots | Limited | **Yes** |

## 7.1 The same chart in both styles


```python
# Plotly Express: one line
fig_px = px.scatter(df, x="Square Meters", y="Price (£)", color="Property Type", title="Plotly Express")
fig_px.show()

# Graph Objects: one trace per category, built by hand
fig_go = go.Figure()
for ptype, group in df.groupby("Property Type"):
    fig_go.add_trace(
        go.Scatter(x=group["Square Meters"], y=group["Price (£)"], mode="markers", name=ptype)
    )
fig_go.update_layout(title="Graph Objects (same chart)", xaxis_title="Square Meters", yaxis_title="Price (£)")
fig_go.show()
```


    
![png](images/chart_52.png)
    



    
![png](images/chart_53.png)
    


## 7.2 Combining charts: `add_trace`
Start from a `px` figure and **add** a graph-object trace — here a bar chart with a line of the overall average.


```python
fig = px.bar(neighborhood_prices, x="Neighborhood", y="Price (£)", title="px.bar + a go.Scatter trace added on top")

fig.add_trace(
    go.Scatter(
        x=neighborhood_prices["Neighborhood"],
        y=[df["Price (£)"].mean()] * len(neighborhood_prices),
        mode="lines",
        name="Overall mean",
        line=dict(color="red", dash="dash"),
    )
)
fig.show()
```


    
![png](images/chart_54.png)
    


## 7.3 Subplots and a secondary y-axis — `make_subplots`
`make_subplots(rows, cols, ...)` creates a grid; add each trace with `row=` and `col=`. `specs=[[{"secondary_y": True}]]` enables a second y-axis.


```python
# Two charts side by side
fig = make_subplots(rows=1, cols=2, subplot_titles=("Price distribution", "Size distribution"))

fig.add_trace(go.Histogram(x=df["Price (£)"], name="Price", nbinsx=30), row=1, col=1)
fig.add_trace(go.Histogram(x=df["Square Meters"], name="Size", nbinsx=30), row=1, col=2)

fig.update_layout(title="make_subplots: two histograms", showlegend=False)
fig.show()
```


    
![png](images/chart_55.png)
    



```python
# Dual axis: bars = average price, line = number of listings
summary = (
    df.groupby("Neighborhood")
      .agg(avg_price=("Price (£)", "mean"), listings=("Address", "count"))
      .sort_values("avg_price", ascending=False)
      .reset_index()
)

fig = make_subplots(specs=[[{"secondary_y": True}]])
fig.add_trace(go.Bar(x=summary["Neighborhood"], y=summary["avg_price"], name="Average price (£)"), secondary_y=False)
fig.add_trace(go.Scatter(x=summary["Neighborhood"], y=summary["listings"], name="Listings", mode="lines+markers"), secondary_y=True)

fig.update_layout(title="Secondary y-axis: average price and number of listings")
fig.update_yaxes(title_text="Average price (£)", secondary_y=False)
fig.update_yaxes(title_text="Number of listings", range=[0, 130], secondary_y=True)
fig.show()
```


    
![png](images/chart_56.png)
    


<a id="part8"></a>
# Part 8: Exporting

| Goal | Code | Needs |
|---|---|---|
| Interactive HTML page | `fig.write_html("chart.html")` | nothing |
| Smaller HTML (loads plotly.js from the internet) | `fig.write_html("chart.html", include_plotlyjs="cdn")` | internet to open |
| Static image | `fig.write_image("chart.png")` (`.svg`, `.pdf`, `.jpeg`, `.webp`) | `kaleido` |
| JSON (re-open later) | `fig.write_json("chart.json")` → `pio.read_json(...)` | nothing |
| HTML as a string (embed in a website) | `fig.to_html(full_html=False)` | nothing |
| Toolbar / behaviour of `show()` | `fig.show(config={...})` | nothing |

The exported HTML file keeps **all interactivity** (hover, zoom, dropdowns, animation) and can be shared and opened in any browser.


```python
import os
os.makedirs("outputs", exist_ok=True)

fig = px.scatter(
    df, x="Square Meters", y="Price (£)", color="Property Type",
    hover_name="Address", title="London Property Size and Price",
)

fig.write_html("outputs/london_property_scatter.html", include_plotlyjs="cdn")   # interactive
fig.write_image("outputs/london_property_scatter.png", scale=2)                    # static
fig.write_json("outputs/london_property_scatter.json")                             # re-loadable

for f in sorted(os.listdir("outputs")):
    print(f"{f:<35} {os.path.getsize(os.path.join('outputs', f)) / 1024:8.1f} KB")
```

    london_property_scatter.html            35.4 KB
    london_property_scatter.json            34.4 KB
    london_property_scatter.png            273.2 KB



```python
# Re-open a figure saved as JSON
restored = pio.read_json("outputs/london_property_scatter.json")
print(type(restored).__name__, "with", len(restored.data), "traces")
```

    Figure with 3 traces


### Configuring the toolbar and behaviour — `config`
`fig.show(config=...)` (and `write_html(config=...)`) controls the *modebar* and mouse behavior:

| Key | Effect |
|---|---|
| `displayModeBar` | `True` / `False` / `"hover"` |
| `displaylogo` | Hide the Plotly logo |
| `scrollZoom` | Zoom with the mouse wheel |
| `modeBarButtonsToRemove` | e.g. `["lasso2d", "select2d"]` |
| `toImageButtonOptions` | Format / size of the camera-button download |
| `staticPlot` | Turn the chart into a non-interactive image |


```python
fig = px.scatter(df, x="Square Meters", y="Price (£)", color="Property Type", title="Mouse-wheel zoom enabled, logo hidden")
fig.show(config={
    "scrollZoom": True,
    "displaylogo": False,
    "modeBarButtonsToRemove": ["lasso2d", "select2d"],
    "toImageButtonOptions": {"format": "png", "filename": "london_scatter", "scale": 2},
})
```


    
![png](images/chart_57.png)
    


<a id="part9"></a>
# Part 9: Dash — From Chart to Web App

**Dash** (built on Plotly, Flask and React) lets you publish charts as a **web dashboard in pure Python**.

| Concept | Meaning |
|---|---|
| `app = Dash(__name__)` | The application |
| `app.layout = html.Div([...])` | The page: HTML elements (`html.*`) and components (`dcc.Graph`, `dcc.Dropdown`, `dcc.Slider` …) |
| `@callback(Output, Input)` | A Python function that re-runs when an input changes and updates an output (e.g. redraws a figure) |
| `app.run(debug=True)` | Starts a local server (default: <http://127.0.0.1:8050>) |

The cell below writes a small dashboard to `dash_app.py`: a dropdown selects a **neighborhood**, and a callback redraws the scatter plot for it.


```python
%%writefile dash_app.py
import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output, callback

df = pd.read_csv("data/london_houses.csv", encoding="latin1")

app = Dash(__name__)

app.layout = html.Div(
    [
        html.H2("London Houses Dashboard"),
        dcc.Dropdown(
            id="neighborhood",
            options=[{"label": "All neighborhoods", "value": "All"}]
            + [{"label": n, "value": n} for n in sorted(df["Neighborhood"].unique())],
            value="All",
            clearable=False,
            style={"width": "320px"},
        ),
        dcc.Graph(id="scatter"),
    ],
    style={"fontFamily": "sans-serif", "margin": "24px"},
)


@callback(Output("scatter", "figure"), Input("neighborhood", "value"))
def update_chart(neighborhood):
    data = df if neighborhood == "All" else df[df["Neighborhood"] == neighborhood]
    fig = px.scatter(
        data,
        x="Square Meters",
        y="Price (£)",
        color="Property Type",
        hover_name="Address",
        title=f"Size vs. Price - {neighborhood}",
    )
    return fig


if __name__ == "__main__":
    app.run(debug=True)
```

    Writing dash_app.py


Run it from a terminal with `python dash_app.py`, then open <http://127.0.0.1:8050>. Inside this notebook we only **import** the app (we do not start a server) and call the callback function directly to prove it works:


```python
import importlib, dash_app
importlib.reload(dash_app)

print("App object      :", type(dash_app.app).__name__)
print("Layout children :", [type(c).__name__ for c in dash_app.app.layout.children])

# The callback is plain Python - call it directly to get the figure it would return
dash_app.update_chart("Chelsea").show()
```

    App object      : Dash
    Layout children : ['H2', 'Dropdown', 'Graph']



    
![png](images/chart_58.png)
    


<a id="part10"></a>
# Part 10: Practical Project — London Property Analysis

**Goal:** explore London property prices and their drivers with interactive charts and explain what they *suggest*.

Questions:
1. Which neighborhoods have the highest average property prices?
2. How does property size relate to price?
3. How do prices differ across property types?
4. Does building status appear to be associated with different price distributions?
5. How do property characteristics vary across neighborhoods?

## Task 1: Neighborhood price comparison
Bar chart of the **average price by neighborhood**, sorted.


```python
# Project Task 1
t1 = (
    df.groupby("Neighborhood", as_index=False)["Price (£)"].mean()
      .sort_values("Price (£)", ascending=False)
)

fig = px.bar(
    t1,
    x="Neighborhood",
    y="Price (£)",
    color="Price (£)",
    color_continuous_scale="Blues",
    text_auto=".3s",
    title="Task 1 - Average Property Price by Neighborhood",
)
fig.update_layout(coloraxis_showscale=False, yaxis_title="Average price (£)")
fig.show()
```


    
![png](images/chart_59.png)
    


## Task 2: Property size and price
Scatter plot of size vs. price, colored by property type, with useful hover information.


```python
# Project Task 2
fig = px.scatter(
    df,
    x="Square Meters",
    y="Price (£)",
    color="Property Type",
    hover_name="Address",
    hover_data=["Neighborhood", "Bedrooms", "Bathrooms", "Building Status"],
    trendline="ols",
    opacity=0.6,
    title="Task 2 - Property Size vs. Price",
)
fig.show()
```


    
![png](images/chart_60.png)
    


## Task 3: Price distribution
Box plot comparing price distributions across property types.


```python
# Project Task 3
fig = px.box(
    df,
    x="Property Type",
    y="Price (£)",
    color="Property Type",
    points="outliers",
    title="Task 3 - Price Distribution by Property Type",
)
fig.update_layout(showlegend=False)
fig.show()

display(df.groupby("Property Type")["Price (£)"].describe().round(0))
```


    
![png](images/chart_61.png)
    



|                |   ('count', 'Unnamed: 1_level_1') |   ('mean', 'Unnamed: 2_level_1') |   ('std', 'Unnamed: 3_level_1') |   ('min', 'Unnamed: 4_level_1') |   ('25%', 'Unnamed: 5_level_1') |   ('50%', 'Unnamed: 6_level_1') |   ('75%', 'Unnamed: 7_level_1') |   ('max', 'Unnamed: 8_level_1') |
|:---------------|----------------------------------:|---------------------------------:|--------------------------------:|--------------------------------:|--------------------------------:|--------------------------------:|--------------------------------:|--------------------------------:|
| Apartment      |                               306 |                      1.46973e+06 |                          670362 |                          386666 |                 893000          |                     1.40167e+06 |                     1.91883e+06 |                       3.24e+06  |
| Detached House |                               349 |                      2.19127e+06 |                          960097 |                          500000 |                      1.416e+06  |                     2.128e+06   |                     2.842e+06   |                       4.98e+06  |
| Semi-Detached  |                               345 |                      1.81541e+06 |                          816635 |                          472000 |                      1.1424e+06 |                     1.7664e+06  |                     2.3104e+06  |                       3.984e+06 |


## Task 4: Property characteristics
Average number of **bedrooms** across property types, with a category breakdown (here: garden yes / no).


```python
# Project Task 4
t4 = df.groupby(["Property Type", "Garden"], as_index=False)["Bedrooms"].mean()

fig = px.bar(
    t4,
    x="Property Type",
    y="Bedrooms",
    color="Garden",
    barmode="group",
    text_auto=".2f",
    title="Task 4 - Average Bedrooms by Property Type and Garden",
)
fig.update_layout(yaxis_title="Average bedrooms", yaxis_range=[0, 4])
fig.show()
```


    
![png](images/chart_62.png)
    


## Task 5: Summary visualization — *is price driven by size or by location?*
Neighborhood averages mix two effects: **how big** the homes are and **how expensive each square meter is**. Compute the **price per m²** and compare neighborhoods and property types in one heatmap.


```python
# Project Task 5
df["Price per m²"] = df["Price (£)"] / df["Square Meters"]

pivot = (
    df.pivot_table(index="Property Type", columns="Neighborhood", values="Price per m²", aggfunc="mean")
      .loc[:, lambda d: d.mean().sort_values(ascending=False).index]
)

fig = px.imshow(
    pivot.round(0),
    text_auto=",.0f",
    color_continuous_scale="YlOrRd",
    aspect="auto",
    title="Task 5 - Average Price per m² (£) by Neighborhood and Property Type",
)
fig.update_layout(width=1000, height=380, coloraxis_colorbar_title="£ / m²")
fig.show()

display(
    df.groupby("Neighborhood")
      .agg(avg_size_m2=("Square Meters", "mean"), avg_price=("Price (£)", "mean"), avg_price_per_m2=("Price per m²", "mean"))
      .sort_values("avg_price_per_m2", ascending=False)
      .round(0)
)
```


    
![png](images/chart_63.png)
    



|              |   ('avg_size_m2', 'Unnamed: 1_level_1') |   ('avg_price', 'Unnamed: 2_level_1') |   ('avg_price_per_m2', 'Unnamed: 3_level_1') |
|:-------------|----------------------------------------:|--------------------------------------:|---------------------------------------------:|
| Chelsea      |                                     148 |                           2.45289e+06 |                                        16723 |
| Kensington   |                                     149 |                           2.28223e+06 |                                        15289 |
| Westminster  |                                     151 |                           2.29144e+06 |                                        15037 |
| Notting Hill |                                     146 |                           1.95759e+06 |                                        13444 |
| Marylebone   |                                     146 |                           1.82498e+06 |                                        12575 |
| Soho         |                                     154 |                           1.78112e+06 |                                        11608 |
| Camden       |                                     151 |                           1.62633e+06 |                                        10768 |
| Islington    |                                     151 |                           1.50737e+06 |                                        10045 |
| Shoreditch   |                                     150 |                           1.33283e+06 |                                         8940 |
| Greenwich    |                                     152 |                           1.26941e+06 |                                         8296 |


### A surprising check
How much does the price per m² vary **inside** one neighborhood / property-type combination? And does `Building Status` change it?


```python
within = df.groupby(["Neighborhood", "Property Type"])["Price per m²"].std()
print("Largest std of price per m² inside a neighborhood+type group: £%.4f" % within.max())

by_status = df.groupby(["Neighborhood", "Property Type", "Building Status"])["Price per m²"].mean().unstack()
print("Largest gap between New / Old / Renovated inside a group     : £%.4f per m²" % (by_status.max(axis=1) - by_status.min(axis=1)).max())
```

    Largest std of price per m² inside a neighborhood+type group: £0.0051
    Largest gap between New / Old / Renovated inside a group     : £0.0036 per m²


### Project reflection

1. **Location sets the price level.** Average prices range from about **£1.27M in Greenwich** to **£2.45M in Chelsea** — nearly double. Average property size is almost identical everywhere (about 146–154 m²), so the gap is not about bigger homes: a square meter in Chelsea (≈ £16.7k on average) costs roughly twice as much as in Greenwich (≈ £8.3k).
2. **Size is the main driver *within* a market.** The correlation between size and price is ≈ 0.79, and the per-type OLS slopes in Task 2 (≈ £9.5k, £12.2k and £14.4k per extra m²) show that every additional square meter adds a large amount. Bedrooms, bathrooms, floors and building age have almost no relationship with price (|r| < 0.04): in this data buyers pay for *space and place*, not for room counts.
3. **Property type changes the price per square meter.** Apartments, semi-detached and detached houses have nearly the same average size (≈ 149–150 m²) yet very different prices (≈ £1.47M, £1.82M, £2.19M). A detached house costs about **50% more per m² than an apartment** in every neighborhood.
4. **Building status makes no difference at all.** New, Renovated and Old buildings overlap completely, and the final check shows that inside each neighborhood + type group their price per m² is **identical** (the tiny differences printed above are pound-rounding). The small gap in raw averages comes only from the slightly smaller size of *Old* buildings.
5. **Warning — this data looks synthetic.** Inside every neighborhood + type group the price per m² is the *same number* (up to pound-rounding), i.e. `price = size × rate(neighborhood, type)`. Real listings are never this clean (condition, view, garden, noise…). For modelling, three features (size, neighborhood, type) would explain almost everything, which is a reminder to **question the data** before trusting any pattern.

> These are **associations in a sample of 1,000 listings**, not proof of cause and effect.

<a id="part11"></a>
# Part 11: Cheat Sheet & Review

## 11.1 Plotly Express functions at a glance

| Category | Functions |
|---|---|
| Basic | `scatter`, `line`, `bar`, `area`, `pie`, `funnel` |
| Distribution | `histogram`, `box`, `violin`, `strip`, `ecdf` |
| 2D grids | `density_heatmap`, `density_contour`, `imshow` |
| Hierarchical | `sunburst`, `treemap`, `icicle` |
| Multi-variable | `scatter_matrix`, `parallel_coordinates`, `parallel_categories` |
| 3D | `scatter_3d`, `line_3d` |
| Polar / ternary | `scatter_polar`, `line_polar`, `bar_polar`, `scatter_ternary` |
| Maps | `scatter_geo`, `choropleth`, `scatter_map`, `choropleth_map` |
| Built-in practice data | `px.data.tips()`, `iris()`, `gapminder()`, `stocks()`, `wind()` |

## 11.2 Workflow template

```python
# 1. Load + inspect
df = pd.read_csv("file.csv", encoding="latin1"); df.info()

# 2. Summarize if you need an average / count
summary = df.groupby("Category", as_index=False)["Value"].mean()

# 3. Draw
fig = px.bar(summary, x="Category", y="Value", color="Category", title="...")

# 4. Polish
fig.update_layout(title_x=0.5, template="plotly_white")
fig.update_traces(marker_line_width=0)
fig.update_xaxes(title="..."); fig.update_yaxes(title="...", tickprefix="£")

# 5. Show / share
fig.show(); fig.write_html("chart.html")
```

## 11.3 Common pitfalls

| Symptom | Cause | Fix |
|---|---|---|
| Bars look like a stack of many pieces / wrong totals | `px.bar` on raw rows (no aggregation) | `groupby(...).mean()` first, or `px.histogram(histfunc="avg")` |
| Weird characters (`�`, `Ã`) in text/columns | Wrong file encoding | `encoding="latin1"` / `"utf-8-sig"` |
| `ValueError: ... not the name of a column` | Typo or different column name (spaces, `£`) | Check `df.columns` |
| Chart blank in a notebook | Wrong renderer / missing front-end | `pio.renderers.default = "browser"` or `"notebook_connected"` |
| `ValueError: ... kaleido` on `write_image` | Static export engine missing | `pip install kaleido` (needs Chrome; run `plotly_get_chrome`) |
| `trendline="ols"` fails | `statsmodels` not installed | `pip install statsmodels` |
| Line chart looks like a scribble | Rows not sorted / x not ordered | `df.sort_values(x)` or aggregate |
| Categories in a strange order | Alphabetical default | `category_orders={"col": [...]}` |
| Animation jumps around | Axis ranges change per frame | Set `range_x`, `range_y` |
| Legend too crowded | Too many categories in `color` | Filter, group small ones into "Other", or use `facet_col` |

## 11.4 Final review

**Q1. What is the main difference between Plotly Express and static libraries such as Matplotlib?**
Plotly produces **interactive**, browser-based charts (hover, zoom, pan, legend toggling) and Plotly Express builds them from a DataFrame in a single call, whereas Matplotlib mainly produces static images and needs more code for the same result.

**Q2. What does the `color` parameter do?**
It maps a column to color: a **categorical** column gives one color per category (plus a legend you can click); a **numeric** column gives a continuous color scale with a color bar.

**Q3. What is the purpose of `hover_data` and `hover_name`?**
`hover_name` sets the **bold heading** of the tooltip (e.g. the address); `hover_data` adds **extra fields** (and can format or hide them).

**Q4. Difference between `update_layout()` and `update_traces()`?**
`update_layout()` changes the **figure as a whole** (title, size, legend, axes, template). `update_traces()` changes the **data series** (marker size, line style, bar text, hover template).

**Q5. How do you save an interactive chart to open in a browser?**
`fig.write_html("chart.html")` — the file keeps all interactivity and needs no Python to open.

**Q6. When should you use `graph_objects` instead of `express`?**
When you need things `px` does not offer directly: several chart types in one figure, secondary axes, custom subplots, or fully custom buttons/menus. You can mix them: start with `px`, then `add_trace()` a `go` trace.

**Q7. Why doesn't `px.bar` average values for me?**
Because Plotly Express plots the rows you give it. Aggregate with `groupby` first — or use `px.histogram` with `histfunc`.

## 11.5 Final task
Pick **one** question about the London housing market (for example: *"Is the detached-house premium the same in every neighborhood?"*), build a chart that answers it, customize it with `update_layout` / `update_traces`, and export it with `write_html`.

## 11.6 Further reading
- GeeksforGeeks: [Using Plotly for Interactive Data Visualization in Python](https://www.geeksforgeeks.org/data-visualization/using-plotly-for-interactive-data-visualization-in-python/)
- Official docs: <https://plotly.com/python/plotly-express/>
- Full API reference: <https://plotly.com/python-api-reference/plotly.express.html>
- Dash: <https://dash.plotly.com/>
