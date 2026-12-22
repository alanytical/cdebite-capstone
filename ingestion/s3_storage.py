import hashlib
from pathlib import Path

import boto3
from botocore.exceptions import ClientError

from ingestion.storage_config import AWS_REGION, DATA_LAKE_BUCKET


def calculate_file_hash(local_path):
    file = Path(local_path)

    content = file.read_bytes()

    file_hash = hashlib.sha256(content).hexdigest()

    return file_hash


def get_s3_file_hash(s3_key):
    s3 = boto3.client("s3", region_name=AWS_REGION)

    try:
        response = s3.head_object(
            Bucket=DATA_LAKE_BUCKET,
            Key=s3_key
        )

        metadata = response["Metadata"]

        return metadata.get("sha256")

    except ClientError as error:
        error_code = error.response["Error"]["Code"]

        if error_code == "404":
            return None

        raise


def upload_file(local_path, s3_key):
    local_path = Path(local_path)

    if not local_path.is_file():
        raise FileNotFoundError(f"File not found: {local_path}")

    file_hash = calculate_file_hash(local_path)

    s3_hash = get_s3_file_hash(s3_key)

    if file_hash == s3_hash:
        print(f"Skipped: {s3_key}")
        return "skipped"

    s3 = boto3.client("s3", region_name=AWS_REGION)

    s3.upload_file(
        str(local_path),
        DATA_LAKE_BUCKET,
        s3_key,
        ExtraArgs={"Metadata": {"sha256": file_hash}}
    )

    print(f"Uploaded: s3://{DATA_LAKE_BUCKET}/{s3_key}")

    return "uploaded"