
import json

import boto3


def get_postgres_credentials():
    ssm = boto3.client("ssm", region_name="eu-central-1")

    response = ssm.get_parameter(
        Name="/production/supabase/database/credentials",
        WithDecryption=True
    )

    credentials = json.loads(response["Parameter"]["Value"])

    return credentials
