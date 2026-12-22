from ingestion.warehouse_ingestion import ingest_dataset


row_count = ingest_dataset(
    table_name="test_pipeline_orders",
    source_path="tests/test_snowflake.parquet"
)

assert row_count == 3, "Incorrect warehouse row count"

print("Complete warehouse ingestion test passed")