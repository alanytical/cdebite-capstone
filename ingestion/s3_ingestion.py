
import boto3
from pathlib import Path


SOURCE_BUCKET = "cde-capstone-project"
REGION = "eu-central-1"


def ingest_s3_dataset(dataset_name):

    s3 = boto3.client("s3", region_name=REGION)

    prefix = f"cdebite/{dataset_name}/"

    paginator = s3.get_paginator("list_objects_v2")

    downloaded = 0
    skipped = 0

    for page in paginator.paginate(
        Bucket=SOURCE_BUCKET,
        Prefix=prefix
    ):

        for obj in page.get("Contents", []):

            key = obj["Key"]

            if not key.endswith(".parquet"):
                continue

            relative_path = key.removeprefix("cdebite/")

            local_path = Path("data/raw/s3") / relative_path

            if local_path.exists():
                if local_path.stat().st_size == obj["Size"]:
                    skipped += 1
                    continue

            local_path.parent.mkdir(
                parents=True,
                exist_ok=True
            )

            temp_path = local_path.with_suffix(".tmp")

            s3.download_file(
                SOURCE_BUCKET,
                key,
                str(temp_path)
            )

            temp_path.replace(local_path)

            downloaded += 1

    print(f"{dataset_name}:")
    print(f"Downloaded files: {downloaded}")
    print(f"Skipped files: {skipped}")


if __name__ == "__main__":

    datasets = ["app_events", "driver_gps_pings"]

    for dataset in datasets:
        ingest_s3_dataset(dataset)
