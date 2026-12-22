from ingestion.snowflake_loader import load_dataset
from ingestion.snowflake_connection import get_snowflake_connection


print("\nTEST 1: Repeatable loading")

for run in range(2):
    print(f"Run {run + 1}")

    load_dataset(
        table_name="test_automated_orders",
        stage_folder="s3_test",
        expected_rows=3
    )


print("\nTEST 2: Failed validation")

try:
    load_dataset(
        table_name="test_automated_orders",
        stage_folder="s3_test",
        expected_rows=10
    )

except ValueError as error:
    print(f"Expected failure: {error}")

else:
    raise AssertionError("Validation should have failed")


print("\nTEST 3: Verify existing data")

connection = get_snowflake_connection()
cursor = connection.cursor()

try:
    cursor.execute("""
        SELECT COUNT(*)
        FROM CDEBITE_DB.RAW.TEST_AUTOMATED_ORDERS
    """)

    row_count = cursor.fetchone()[0]

    assert row_count == 3, "Existing row count changed"

    print(f"Existing rows: {row_count}")
    print("All tests passed")

finally:
    cursor.close()
    connection.close()