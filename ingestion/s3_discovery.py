import boto3

from ingestion.storage_config import AWS_REGION, DATA_LAKE_BUCKET


def discover_files(source_path):
    s3 = boto3.client("s3", region_name=AWS_REGION)

    paginator = s3.get_paginator("list_objects_v2")

    files = []

    for page in paginator.paginate(
        Bucket=DATA_LAKE_BUCKET,
        Prefix=source_path
    ):
        for obj in page.get("Contents", []):
            key = obj["Key"]

            if not key.endswith(".parquet"):
                continue

            if source_path.endswith("/") or key == source_path:
                files.append(key)

    if not files:
        raise FileNotFoundError(
            f"No Parquet files found: {source_path}"
        )

    return sorted(files)