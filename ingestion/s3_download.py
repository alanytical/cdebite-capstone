from pathlib import Path

import boto3
from botocore.exceptions import ClientError

from ingestion.storage_config import AWS_REGION, DATA_LAKE_BUCKET


def download_file(s3_key, local_path):
    local_path = Path(local_path)

    local_path.parent.mkdir(parents=True, exist_ok=True)

    s3 = boto3.client("s3", region_name=AWS_REGION)

    try:
        s3.download_file(
            DATA_LAKE_BUCKET,
            s3_key,
            str(local_path)
        )

        print(f"Downloaded: {local_path}")

        return True

    except ClientError as error:
        error_code = error.response["Error"]["Code"]

        if error_code == "404":
            print(f"File not found in S3: {s3_key}")

            return False

        raise