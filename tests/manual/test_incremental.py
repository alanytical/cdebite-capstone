
import pandas as pd

from ingestion.postgres_ingestion import extract_table, merge_data

df = pd.read_parquet("data/raw/postgres/orders.parquet")

watermark = df["updated_at"].max()

new_df = extract_table("orders", "updated_at", watermark)

merged_df = merge_data(df, new_df, "order_id")

print("Existing rows:", len(df))
print("Incremental rows:", len(new_df))
print("Merged rows:", len(merged_df))
print("Duplicate IDs:", merged_df["order_id"].duplicated().sum())
