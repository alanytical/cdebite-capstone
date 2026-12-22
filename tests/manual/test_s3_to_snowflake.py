from ingestion.snowflake_storage import transfer_file


row_count = transfer_file(
    s3_key="tests/test_snowflake.parquet",
    stage_folder="numbered_test",
    file_number=1
)

assert row_count == 3, "Incorrect Parquet row count"

print(f"Verified rows: {row_count}")