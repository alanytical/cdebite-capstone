from pathlib import Path
from tempfile import TemporaryDirectory

import pyarrow.parquet as pq

from ingestion.s3_download import download_file
from ingestion.snowflake_connection import get_snowflake_connection


def transfer_file(s3_key, stage_folder, file_number=1):
    with TemporaryDirectory() as temp_dir:
        file_name = Path(s3_key).name
        unique_name = f"{file_number}_{file_name}"

        local_path = Path(temp_dir) / unique_name

        downloaded = download_file(s3_key, local_path)

        if not downloaded:
            raise FileNotFoundError(s3_key)

        parquet_file = pq.ParquetFile(local_path)
        row_count = parquet_file.metadata.num_rows

        connection = get_snowflake_connection()
        cursor = connection.cursor()

        try:
            query = f"""
                PUT '{local_path.as_uri()}'
                @CDEBITE_DB.RAW.RAW_STAGE/{stage_folder}/
                AUTO_COMPRESS = FALSE
                OVERWRITE = TRUE
            """

            cursor.execute(query)

            results = cursor.fetchall()

            for row in results:
                print(row)

            if len(results) != 1 or results[0][6] != "UPLOADED":
                raise RuntimeError(
                    f"Upload unsuccessful: {s3_key}"
                )

        finally:
            cursor.close()
            connection.close()

    print(f"Transfer completed: {s3_key}")
    print(f"Parquet rows: {row_count}")

    return row_count