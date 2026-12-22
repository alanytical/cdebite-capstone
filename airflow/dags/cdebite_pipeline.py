
import json
import logging
import os
from datetime import timedelta
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

import pendulum
from airflow.providers.standard.operators.bash import BashOperator
from airflow.sdk import DAG

logger = logging.getLogger(__name__)

PROJECT_DIR = Path(
    os.getenv("CDEBITE_PROJECT_DIR", "/opt/airflow/cdebite")
)

PYTHON = os.getenv(
    "CDEBITE_PYTHON",
    "/opt/airflow/venv-ingestion/bin/python",
)

DBT = os.getenv(
    "CDEBITE_DBT",
    "/opt/airflow/venv-dbt/bin/dbt",
)


def send_failure_alert(context):
    try:
        token = os.environ["TELEGRAM_BOT_TOKEN"]
        chat_id = os.environ["TELEGRAM_CHAT_ID"]

        task = context["task_instance"]

        message = (
            "CDEBite Pipeline Failure\n"
            f"DAG: {task.dag_id}\n"
            f"Task: {task.task_id}\n"
            f"Run ID: {task.run_id}\n"
            "Status: Failed"
        )

        url = f"https://api.telegram.org/bot{token}/sendMessage"

        data = urlencode({
            "chat_id": chat_id,
            "text": message,
        }).encode()

        with urlopen(url, data=data, timeout=15) as response:
            result = json.load(response)

        if result["ok"]:
            logger.info("Telegram failure notification sent.")
        else:
            logger.error("Telegram rejected the notification.")

    # Prevent notification errors from propagating.
    # Log only the error type to protect sensitive credentials.
    except Exception as error:  # noqa: BLE001
        logger.error(
            "Telegram notification failed: %s",
            type(error).__name__,
        )


with DAG(
    dag_id="cdebite_pipeline",
    description="CDEBite end-to-end data pipeline",
    start_date=pendulum.datetime(2026, 12, 22, tz="UTC"),
    schedule="0 6 * * *",
    catchup=False,
    max_active_runs=1,
    default_args={
        "retries": 2,
        "retry_delay": timedelta(minutes=5),
        "on_failure_callback": send_failure_alert,
    },
    tags=["cdebite", "capstone"],
) as dag:

    extract_postgres = BashOperator(
        task_id="extract_postgres",
        bash_command=f"{PYTHON} -m ingestion.postgres_ingestion",
        cwd=str(PROJECT_DIR),
    )

    extract_s3 = BashOperator(
        task_id="extract_s3",
        bash_command=f"{PYTHON} -m ingestion.s3_ingestion",
        cwd=str(PROJECT_DIR),
    )

    extract_google_sheets = BashOperator(
        task_id="extract_google_sheets",
        bash_command=f"{PYTHON} -m ingestion.google_sheets_ingestion",
        cwd=str(PROJECT_DIR),
    )

    upload_raw_data = BashOperator(
        task_id="upload_raw_data",
        bash_command=(
            f'{PYTHON} -c "from ingestion.upload_raw_data '
            'import upload_raw_data; upload_raw_data(dry_run=False)"'
        ),
        cwd=str(PROJECT_DIR),
    )

    load_snowflake = BashOperator(
        task_id="load_snowflake",
        bash_command=f"{PYTHON} -m ingestion.warehouse_ingestion",
        cwd=str(PROJECT_DIR),
    )

    run_dbt = BashOperator(
        task_id="run_dbt",
        bash_command=f"{DBT} build --profiles-dir .",
        cwd=str(PROJECT_DIR / "dbt" / "cdebite"),
    )

    [
        extract_postgres,
        extract_s3,
        extract_google_sheets,
    ] >> upload_raw_data >> load_snowflake >> run_dbt
