# Retail Multi-Domain & Interactive Data Visualization
**Reese (Reezy) Hudson** | Python portfolio project

## Overview
A professional extension of `RHudson_Sales_Visuals.ipynb`, an undergraduate visualization exercise. Four independent case studies demonstrate portable data ingestion, validation, descriptive analytics, and static and interactive reporting. The objective is to communicate patterns without conflating unrelated datasets.

## Findings
| Case study | Records | Findings |
|---|---:|---|
| Retail sales | 12 | Total 172,064; mean 14,338.67 |
| Transactions | 120 | Mean bill 20.91; mean tip 3.10; mean individual tip percentage 14.92% |
| Penguin measurements | 150 | Mean body mass 4250.93 g; three species |
| Daily metrics | 180 | 2025-01-01 to 2025-06-29; Pearson correlation 0.186 |

## Technology and workflow
Python, pandas, NumPy, Matplotlib, Plotly, pytest, Jupyter. CSV → schema validation → independent analysis modules → static PNG and interactive HTML → JSON results. See [methodology](docs/methodology.md) and [data dictionary](docs/data_dictionary.md).

## Installation
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```
Place the four CSVs in `data/` as described in [data instructions](data/README.md).
```bash
python main.py
python -m pytest -q
```
Open interactive HTML files locally in a browser. GitHub file previews do not execute them.

## Visual findings

### Multivariate

![bill length](visualizations/multivariate/bill_length.png)

![correlation](visualizations/multivariate/correlation.png)

![species scatter](visualizations/multivariate/species_scatter.png)

[Interactive chart](visualizations/multivariate/penguins.html)

### Sales

![monthly sales](visualizations/sales/monthly_sales.png)

![product sales](visualizations/sales/product_sales.png)

![region sales](visualizations/sales/region_sales.png)

### Time Series

![daily change](visualizations/time_series/daily_change.png)

![daily trends](visualizations/time_series/daily_trends.png)

![rolling](visualizations/time_series/rolling.png)

[Interactive chart](visualizations/time_series/time_series.html)

### Transactions

![bill distribution](visualizations/transactions/bill_distribution.png)

![meal comparison](visualizations/transactions/meal_comparison.png)

![tip distribution](visualizations/transactions/tip_distribution.png)

[Interactive chart](visualizations/transactions/transactions.html)

## Limitations and attribution
Original coursework by Reese (Reezy) Hudson. Dataset origins, authenticity, and redistribution rights are unverified. Raw CSVs are excluded; interactive charts embed point-level source values and should remain local until permission is established. Sales rows cover only one region/product combination per month; totals are not comprehensive market performance. Monetary units are unspecified. Penguin measurements are not business data. Generic time-series metrics have no verified business interpretation. Descriptive associations do not imply causation. The original exercise used Seaborn; this implementation uses Matplotlib and Plotly instead. Six validation tests passed; notebook and interactive browser behavior were not independently tested.
