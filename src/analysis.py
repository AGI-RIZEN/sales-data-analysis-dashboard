"""Exploratory analysis: bar charts, heatmap and trend lines for revenue
and product-level KPIs. Saves each chart as a PNG under charts/.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

BASE_DIR = Path(__file__).resolve().parent.parent
CLEAN_PATH = BASE_DIR / "data" / "cleaned_sales_data.csv"
CHARTS_DIR = BASE_DIR / "charts"


def load_clean(path: Path = CLEAN_PATH) -> pd.DataFrame:
    return pd.read_csv(path, parse_dates=["order_date"])


def revenue_by_product_chart(df: pd.DataFrame, out_dir: Path = CHARTS_DIR) -> Path:
    totals = df.groupby("product")["revenue"].sum().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(8, 5))
    totals.plot(kind="bar", ax=ax, color="#4C72B0")
    ax.set_title("Total Revenue by Product")
    ax.set_ylabel("Revenue ($)")
    ax.set_xlabel("Product")
    fig.tight_layout()
    out_path = out_dir / "revenue_by_product.png"
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    return out_path


def region_product_heatmap(df: pd.DataFrame, out_dir: Path = CHARTS_DIR) -> Path:
    pivot = df.pivot_table(values="revenue", index="region", columns="product", aggfunc="sum")
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.heatmap(pivot, annot=True, fmt=".0f", cmap="YlGnBu", ax=ax)
    ax.set_title("Revenue Heatmap: Region x Product")
    fig.tight_layout()
    out_path = out_dir / "region_product_heatmap.png"
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    return out_path


def monthly_revenue_trend(df: pd.DataFrame, out_dir: Path = CHARTS_DIR) -> Path:
    monthly = df.groupby("month")["revenue"].sum().sort_index()
    fig, ax = plt.subplots(figsize=(9, 5))
    monthly.plot(kind="line", marker="o", ax=ax, color="#C44E52")
    ax.set_title("Monthly Revenue Trend")
    ax.set_ylabel("Revenue ($)")
    ax.set_xlabel("Month")
    ax.tick_params(axis="x", rotation=45)
    fig.tight_layout()
    out_path = out_dir / "monthly_revenue_trend.png"
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    return out_path


def run_all() -> None:
    CHARTS_DIR.mkdir(parents=True, exist_ok=True)
    df = load_clean()
    paths = [
        revenue_by_product_chart(df),
        region_product_heatmap(df),
        monthly_revenue_trend(df),
    ]
    for p in paths:
        print(f"Saved chart: {p}")


if __name__ == "__main__":
    run_all()
