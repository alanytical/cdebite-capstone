
from pathlib import Path

import pandas as pd

from ingestion.google_sheets_config import SPREADSHEETS
from ingestion.google_sheets_connection import get_google_sheets_connection


def extract_sheet(client, spreadsheet_id):

    spreadsheet = client.open_by_key(spreadsheet_id)

    worksheet = spreadsheet.worksheet("Sheet1")

    rows = worksheet.get_all_values()

    column_names = rows[0]

    records = rows[1:]

    df = pd.DataFrame(records, columns=column_names)

    return df


def ingest_sheet(client, dataset_name, spreadsheet_id):

    df = extract_sheet(client, spreadsheet_id)

    file_path = Path(
        f"data/raw/google_sheets/{dataset_name}.parquet"
    )

    file_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    temp_path = file_path.with_suffix(".tmp")

    df.to_parquet(temp_path, index=False)

    temp_path.replace(file_path)

    print(f"{dataset_name}: {len(df)} rows saved")
    print(f"Columns: {len(df.columns)}")

    return len(df)


if __name__ == "__main__":

    client = get_google_sheets_connection()

    total_rows = 0

    for dataset_name, spreadsheet_id in SPREADSHEETS.items():

        row_count = ingest_sheet(
            client,
            dataset_name,
            spreadsheet_id
        )

        total_rows += row_count

    print(f"\nTotal Google Sheets rows: {total_rows}")
