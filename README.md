# Sales Data Analysis Dashboard

A Python/Pandas pipeline that cleans raw sales data, runs exploratory analysis,
and produces an automated monthly performance report.

**Tech stack:** Python, Pandas, Matplotlib, Seaborn

## What it does

- **Cleans and processes raw sales data** — imputes missing `unit_price` /
  `units_sold` values per product (median-based), and caps revenue outliers
  using the IQR method (`src/clean_data.py`).
- **Exploratory analysis** — bar chart of revenue by product, a region x
  product revenue heatmap, and a monthly revenue trend line
  (`src/analysis.py`).
- **Automated monthly reporting** — generates a Markdown report summarizing
  total revenue, month-over-month change, and top performers by product and
  region (`src/generate_report.py`).

## Charts

| Revenue by Product | Region x Product Heatmap | Monthly Revenue Trend |
|---|---|---|
| ![Revenue by product](charts/revenue_by_product.png) | ![Heatmap](charts/region_product_heatmap.png) | ![Trend](charts/monthly_revenue_trend.png) |

## Sample report

See [`reports/sales_report_latest.md`](reports/sales_report_latest.md) for a
generated example (built from the synthetic dataset in `data/`).

## Project structure

```
sales-data-analysis-dashboard/
├── data/                       # raw + cleaned sales data (CSV)
├── charts/                     # generated chart PNGs
├── reports/                    # generated Markdown reports
├── src/
│   ├── generate_sample_data.py # synthesizes a raw dataset with gaps/outliers
│   ├── clean_data.py           # missing-value handling + outlier capping
│   ├── analysis.py             # EDA charts
│   └── generate_report.py      # monthly report generator
└── main.py                     # runs the full pipeline end-to-end
```

## Running it

```bash
pip install -r requirements.txt
python main.py
```

This regenerates the sample dataset, cleans it, rebuilds all charts under
`charts/`, and writes a fresh report to `reports/sales_report_latest.md`.

To run against real data instead of the synthetic sample, point
`src/clean_data.py`'s `RAW_PATH` at your own CSV with the columns
`order_date, product, region, units_sold, unit_price`.
