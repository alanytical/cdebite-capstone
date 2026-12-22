from pathlib import Path

from ingestion.s3_download import download_file


def restore_snapshot(table_name):
    local_path = Path(f"data/raw/postgres/{table_name}.parquet")

    s3_key = local_path.relative_to("data").as_posix()

    restored = download_file(s3_key, local_path)

    return restored