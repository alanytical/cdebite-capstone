from pathlib import Path

from ingestion.s3_storage import upload_file


def upload_raw_data(dry_run=True):
    folder = Path("data/raw")

    files = list(folder.rglob("*.parquet"))

    uploaded = 0
    skipped = 0

    for file in files:
        s3_key = file.relative_to("data").as_posix()

        if dry_run:
            print(f"Would upload: {s3_key}")

        else:
            result = upload_file(file, s3_key)

            if result == "uploaded":
                uploaded += 1

            elif result == "skipped":
                skipped += 1

    print("\nUpload summary")
    print(f"Total files found: {len(files)}")
    print(f"Uploaded files: {uploaded}")
    print(f"Skipped files: {skipped}")


if __name__ == "__main__":
    upload_raw_data()