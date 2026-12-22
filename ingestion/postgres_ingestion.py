from pathlib import Path

import pandas as pd
from psycopg2 import sql

from ingestion.postgres_connection import get_postgres_connection
from ingestion.restore_snapshot import restore_snapshot


def extract_table(table_name, watermark_column=None, watermark=None):
    connection = get_postgres_connection()
    cursor = connection.cursor()

    try:
        query = sql.SQL("SELECT * FROM {}.{}").format(
            sql.Identifier("cde_capstone_project"),
            sql.Identifier(table_name)
        )

        if watermark_column is not None and watermark is not None:
            query = query + sql.SQL(" WHERE {} >= %s").format(
                sql.Identifier(watermark_column)
            )

            cursor.execute(query, (watermark,))

        else:
            cursor.execute(query)

        result = cursor.fetchall()

        column_names = []

        for column in cursor.description:
            column_names.append(column.name)

        df = pd.DataFrame(result, columns=column_names)

        return df

    finally:
        cursor.close()
        connection.close()


def merge_data(existing_df, new_df, primary_key):
    combined_df = pd.concat(
        [existing_df, new_df],
        ignore_index=True
    )

    merged_df = combined_df.drop_duplicates(
        subset=[primary_key],
        keep="last"
    )

    return merged_df


def ingest_table(table_name, primary_key, watermark_column=None):
    file_path = Path(f"data/raw/postgres/{table_name}.parquet")

    file_path.parent.mkdir(parents=True, exist_ok=True)

    if watermark_column is not None:
        restore_snapshot(table_name)

    if file_path.exists() and watermark_column is not None:
        existing_df = pd.read_parquet(file_path)

        watermark = existing_df[watermark_column].max()

        if pd.isna(watermark):
            df = extract_table(table_name)

        else:
            new_df = extract_table(
                table_name,
                watermark_column,
                watermark
            )

            print(f"Incremental rows: {len(new_df)}")

            df = merge_data(existing_df, new_df, primary_key)

    else:
        df = extract_table(table_name)

        print(f"Full extraction rows: {len(df)}")

    if df[primary_key].isna().any():
        raise ValueError(f"Missing primary keys in {table_name}")

    if df[primary_key].duplicated().any():
        raise ValueError(f"Duplicate primary keys in {table_name}")

    temp_path = file_path.with_suffix(".tmp")

    df.to_parquet(temp_path, index=False)

    temp_path.replace(file_path)

    print(f"{table_name}: {len(df)} total rows saved")

    return len(df)


if __name__ == "__main__":
    tables = [
        ("restaurants", "restaurant_id", "updated_at"),
        ("users", "user_id", "updated_at"),
        ("couriers", "courier_id", None),
        ("orders", "order_id", "updated_at"),
        ("order_items", "order_item_id", None),
        ("payments", "payment_id", "updated_at")
    ]

    total_rows = 0

    for table, primary_key, watermark_column in tables:
        print(f"\nProcessing {table}...")

        row_count = ingest_table(
            table,
            primary_key,
            watermark_column
        )

        total_rows = total_rows + row_count

    print(f"\nTotal stored rows: {total_rows}")