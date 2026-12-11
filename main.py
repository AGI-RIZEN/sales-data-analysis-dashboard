"""Runs the full pipeline: generate sample data -> clean -> analyze -> report."""
from src import generate_sample_data, clean_data, analysis, generate_report


def main() -> None:
    generate_sample_data.OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    raw = generate_sample_data.generate()
    raw.to_csv(generate_sample_data.OUT_PATH, index=False)

    cleaned = clean_data.clean(raw)
    clean_data.CLEAN_PATH.parent.mkdir(parents=True, exist_ok=True)
    cleaned.to_csv(clean_data.CLEAN_PATH, index=False)

    analysis.CHARTS_DIR.mkdir(parents=True, exist_ok=True)
    for chart_fn in (analysis.revenue_by_product_chart, analysis.region_product_heatmap, analysis.monthly_revenue_trend):
        print("Saved chart:", chart_fn(cleaned))

    generate_report.REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    report = generate_report.build_report(cleaned)
    out_path = generate_report.REPORTS_DIR / "sales_report_latest.md"
    out_path.write_text(report, encoding="utf-8")
    print("Wrote report:", out_path)


if __name__ == "__main__":
    main()
