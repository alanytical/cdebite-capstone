
import os

import snowflake.connector


def get_snowflake_connection():

    organization = os.environ["TF_VAR_snowflake_organization_name"]
    account = os.environ["TF_VAR_snowflake_account_name"]

    connection = snowflake.connector.connect(
        account=f"{organization}-{account}",
        user=os.environ["SNOWFLAKE_USER"],
        authenticator="SNOWFLAKE_JWT",
        private_key_file="secrets/snowflake_private_key.p8",
        role="ACCOUNTADMIN",
        warehouse="CDEBITE_WH",
        database="CDEBITE_DB",
        schema="RAW"
    )

    return connection
