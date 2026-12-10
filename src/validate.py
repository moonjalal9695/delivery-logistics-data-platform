import pandas as pd


def validate_deliveries(df: pd.DataFrame, required_columns=None) -> dict:
    """ডেটার সমস্যার একটা রিপোর্ট ফেরত দেয়।"""
    nulls = df.isna().sum()
    report = {
        "rows": len(df),
        "columns": list(df.columns),
        "duplicate_rows": int(df.duplicated().sum()),
        "null_counts": {col: int(n) for col, n in nulls.items() if n > 0},
    }
    if required_columns:
        report["missing_columns"] = [c for c in required_columns if c not in df.columns]
    return report


if __name__ == "__main__":
    import pprint

    df = pd.read_csv("data/Delivery_Logistics.csv")
    pprint.pprint(validate_deliveries(df))