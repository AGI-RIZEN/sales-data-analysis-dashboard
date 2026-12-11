"""Cleans the raw sales dataset: handles missing values and caps outliers
using the IQR method, then recomputes derived fields.
"""
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_PATH = BASE_DIR / "data" / "raw_sales_data.csv"
CLEAN_PATH = BASE_DIR / "data" / "cleaned_sales_data.csv"


def load_raw(path: Path = RAW_PATH) -> pd.DataFrame:
    df = pd.read_csv(path, parse_dates=["order_date"])
    return df


def handle_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    # Numeric gaps filled with the per-product median keeps imputed values
    # realistic instead of skewing toward a single global average.
    df["unit_price"] = df.groupby("product")["unit_price"].transform(
        lambda s: s.fillna(s.median())
    )
    df["units_sold"] = df.groupby("product")["units_sold"].transform(
        lambda s: s.fillna(s.median())
    )
    df["revenue"] = (df["units_sold"] * df["unit_price"]).round(2)
    return df


def cap_outliers(df: pd.DataFrame, column: str = "revenue") -> pd.DataFrame:
    df = df.copy()
    q1, q3 = df[column].quantile([0.25, 0.75])
    iqr = q3 - q1
    lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    df[column] = df[column].clip(lower=lower, upper=upper)
    return df


def clean(df: pd.DataFrame) -> pd.DataFrame:
    df = handle_missing_values(df)
    df = cap_outliers(df, "revenue")
    df["month"] = df["order_date"].dt.to_period("M").astype(str)
    return df


if __name__ == "__main__":
    raw = load_raw()
    cleaned = clean(raw)
    CLEAN_PATH.parent.mkdir(parents=True, exist_ok=True)
    cleaned.to_csv(CLEAN_PATH, index=False)
    print(f"Rows before: {len(raw)}, after: {len(cleaned)}")
    print(f"Wrote cleaned dataset to {CLEAN_PATH}")
