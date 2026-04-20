import pandas as pd
from sqlalchemy import create_engine

parquet_file = "/app/data/green_tripdata_2025-11.parquet"

engine = create_engine("postgresql+psycopg://postgres:postgres@db:5432/ny_taxi")

df = pd.read_parquet(parquet_file)

print("Columns:")
print(df.columns)
print(f"Rows: {len(df)}")

df.to_sql(
    "green_tripdata_2025_11",
    engine,
    if_exists="replace",
    index=False,
    chunksize=100000
)

print("Done loading parquet into Postgres.")

# Load zones CSV
zones = pd.read_csv("/app/data/taxi_zone_lookup.csv")

print(zones.head())

zones.to_sql(
    "taxi_zone_lookup",
    engine,
    if_exists="replace",
    index=False
)

print("Zones table loaded.")