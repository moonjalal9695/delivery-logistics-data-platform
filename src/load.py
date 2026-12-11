import pandas as pd
from sqlalchemy import create_engine, text

DB_URL = "postgresql+psycopg2://de_user:de_pass@127.0.0.1:5433/logistics"
CSV_PATH = "data/Delivery_Logistics.csv"


def load_csv(path: str = CSV_PATH, table: str = "deliveries", schema: str = "raw") -> int:
    engine = create_engine(DB_URL)
    df = pd.read_csv(path)

    with engine.begin() as conn:
        conn.execute(text(f"CREATE SCHEMA IF NOT EXISTS {schema}"))

    df.to_sql(table, engine, schema=schema, if_exists="replace", index=False, chunksize=5000)
    return len(df)


if __name__ == "__main__":
    rows = load_csv()
    print(f"{rows} rows loaded")