"""Generates a synthetic raw sales dataset (with missing values and outliers)
so the pipeline can be run end-to-end without a real data source.
"""
import numpy as np
import pandas as pd
from pathlib import Path

RNG = np.random.default_rng(42)

PRODUCTS = ["Widget A", "Widget B", "Gadget X", "Gadget Y", "Gizmo Z"]
REGIONS = ["North", "South", "East", "West"]

OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "raw_sales_data.csv"


def generate(n_rows: int = 2000) -> pd.DataFrame:
    dates = pd.date_range("2024-01-01", "2024-12-31", freq="D")
    df = pd.DataFrame({
        "order_date": RNG.choice(dates, size=n_rows),
        "product": RNG.choice(PRODUCTS, size=n_rows),
        "region": RNG.choice(REGIONS, size=n_rows),
        "units_sold": RNG.integers(1, 50, size=n_rows),
        "unit_price": RNG.uniform(5, 200, size=n_rows).round(2),
    })
    df["revenue"] = (df["units_sold"] * df["unit_price"]).round(2)

    # Inject missing values
    missing_idx = RNG.choice(df.index, size=int(n_rows * 0.05), replace=False)
    df.loc[missing_idx, "unit_price"] = np.nan

    missing_idx2 = RNG.choice(df.index, size=int(n_rows * 0.03), replace=False)
    df.loc[missing_idx2, "units_sold"] = np.nan

    # Inject outliers in revenue
    outlier_idx = RNG.choice(df.index, size=int(n_rows * 0.01), replace=False)
    df.loc[outlier_idx, "revenue"] *= RNG.uniform(15, 30, size=len(outlier_idx))

    return df.sort_values("order_date").reset_index(drop=True)


if __name__ == "__main__":
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    generate().to_csv(OUT_PATH, index=False)
    print(f"Wrote sample raw dataset to {OUT_PATH}")
