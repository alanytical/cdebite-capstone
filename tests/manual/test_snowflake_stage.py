from pathlib import Path
from ingestion.snowflake_connection import get_snowflake_connection


file_path = Path("data/test_snowflake.parquet").resolve()

connection = get_snowflake_connection()
cursor = connection.cursor()

try:
    query = f"""
        PUT '{file_path.as_uri()}'
        @CDEBITE_DB.RAW.RAW_STAGE/test/
        AUTO_COMPRESS = FALSE
        OVERWRITE = TRUE
    """

    cursor.execute(query)

    results = cursor.fetchall()

    for row in results:
        print(row)

finally:
    cursor.close()
    connection.close()