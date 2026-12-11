"""Automates a monthly report summarizing revenue trends and
product-level performance. Writes a Markdown report under reports/.
"""
from datetime import datetime
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
CLEAN_PATH = BASE_DIR / "data" / "cleaned_sales_data.csv"
REPORTS_DIR = BASE_DIR / "reports"


def load_clean(path: Path = CLEAN_PATH) -> pd.DataFrame:
    return pd.read_csv(path, parse_dates=["order_date"])


def build_report(df: pd.DataFrame) -> str:
    total_revenue = df["revenue"].sum()
    monthly = df.groupby("month")["revenue"].sum().sort_index()
    mom_change = monthly.pct_change().iloc[-1] * 100 if len(monthly) > 1 else 0.0

    by_product = (
        df.groupby("product")
        .agg(total_revenue=("revenue", "sum"), units_sold=("units_sold", "sum"), orders=("product", "count"))
        .sort_values("total_revenue", ascending=False)
    )
    top_product = by_product.index[0]
    by_region = df.groupby("region")["revenue"].sum().sort_values(ascending=False)

    lines = [
        f"# Monthly Sales Report ({datetime.now():%Y-%m-%d})",
        "",
        "## Summary",
        f"- Total revenue: ${total_revenue:,.2f}",
        f"- Latest month-over-month change: {mom_change:+.1f}%",
        f"- Top performing product: **{top_product}**",
        f"- Top performing region: **{by_region.index[0]}**",
        "",
        "## Revenue by Product",
        "",
        "| Product | Total Revenue | Units Sold | Orders |",
        "|---|---|---|---|",
    ]
    for product, row in by_product.iterrows():
        lines.append(f"| {product} | ${row['total_revenue']:,.2f} | {int(row['units_sold'])} | {int(row['orders'])} |")

    lines += ["", "## Revenue by Region", "", "| Region | Total Revenue |", "|---|---|"]
    for region, revenue in by_region.items():
        lines.append(f"| {region} | ${revenue:,.2f} |")

    lines += ["", "## Revenue by Month", "", "| Month | Total Revenue |", "|---|---|"]
    for month, revenue in monthly.items():
        lines.append(f"| {month} | ${revenue:,.2f} |")

    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    report = build_report(load_clean())
    out_path = REPORTS_DIR / f"sales_report_{datetime.now():%Y_%m}.md"
    out_path.write_text(report, encoding="utf-8")
    print(f"Wrote report to {out_path}")
