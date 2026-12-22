
from pathlib import Path
import pyarrow.parquet as pq


datasets = ["app_events", "driver_gps_pings"]

for dataset in datasets:

    folder = Path(f"data/raw/s3/{dataset}")

    files = sorted(folder.rglob("*.parquet"))

    total_rows = 0

    for file in files:

        parquet_file = pq.ParquetFile(file)

        total_rows += parquet_file.metadata.num_rows

    print(f"\nDataset: {dataset}")
    print(f"Total files: {len(files)}")
    print(f"Total rows: {total_rows}")

    if files:
        print("Sample schema:")
        print(pq.read_schema(files[0]))
