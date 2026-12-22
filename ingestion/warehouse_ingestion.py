from uuid import uuid4

from ingestion.s3_discovery import discover_files
from ingestion.snowflake_config import DATASETS
from ingestion.snowflake_connection import get_snowflake_connection
from ingestion.snowflake_loader import load_dataset
from ingestion.snowflake_storage import transfer_file


def clean_stage(stage_folder):
    connection = get_snowflake_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            f"REMOVE @CDEBITE_DB.RAW.RAW_STAGE/{stage_folder}/"
        )

    finally:
        cursor.close()
        connection.close()


def ingest_dataset(table_name, source_path):
    files = discover_files(source_path)

    batch_id = uuid4().hex
    stage_folder = f"{table_name}/{batch_id}"

    expected_rows = 0

    print(f"\nProcessing dataset: {table_name}")
    print(f"Files discovered: {len(files)}")

    for file_number, s3_key in enumerate(files, start=1):
        row_count = transfer_file(
            s3_key,
            stage_folder,
            file_number
        )

        expected_rows += row_count

    actual_rows = load_dataset(
        table_name,
        stage_folder,
        expected_rows
    )

    clean_stage(stage_folder)

    return actual_rows


def ingest_all_datasets():
    total_rows = 0

    for table_name, source_path in DATASETS.items():
        row_count = ingest_dataset(table_name, source_path)

        total_rows += row_count

    print(f"\nTotal warehouse rows loaded: {total_rows}")


if __name__ == "__main__":
    ingest_all_datasets()