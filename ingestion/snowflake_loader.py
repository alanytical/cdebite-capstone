from ingestion.snowflake_connection import get_snowflake_connection


def load_dataset(table_name, stage_folder, expected_rows):
    table_name = table_name.upper()

    target_table = f"CDEBITE_DB.RAW.{table_name}"
    replacement_table = f"{target_table}_NEW"

    stage_path = f"@CDEBITE_DB.RAW.RAW_STAGE/{stage_folder}/"
    file_format = "CDEBITE_DB.RAW.PARQUET_FORMAT"

    connection = get_snowflake_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(f"""
            CREATE OR REPLACE TABLE {replacement_table}
            USING TEMPLATE (
                SELECT ARRAY_AGG(OBJECT_CONSTRUCT(*))
                FROM TABLE(
                    INFER_SCHEMA(
                        LOCATION => '{stage_path}',
                        FILE_FORMAT => '{file_format}',
                        IGNORE_CASE => TRUE
                    )
                )
            )
        """)

        cursor.execute(f"""
            COPY INTO {replacement_table}
            FROM {stage_path}
            FILE_FORMAT = (FORMAT_NAME = '{file_format}')
            MATCH_BY_COLUMN_NAME = CASE_INSENSITIVE
            ON_ERROR = ABORT_STATEMENT
        """)

        cursor.execute(f"""
            SELECT COUNT(*)
            FROM {replacement_table}
        """)

        actual_rows = cursor.fetchone()[0]

        if actual_rows != expected_rows:
            raise ValueError(
                f"Expected {expected_rows} rows, "
                f"but loaded {actual_rows}"
            )

        cursor.execute(f"""
            CREATE TABLE IF NOT EXISTS {target_table}
            LIKE {replacement_table}
        """)

        cursor.execute(f"""
            ALTER TABLE {target_table}
            SWAP WITH {replacement_table}
        """)

        cursor.execute(f"""
            DROP TABLE {replacement_table}
        """)

        print(f"{table_name}: {actual_rows} rows loaded")

        return actual_rows

    finally:
        cursor.close()
        connection.close()