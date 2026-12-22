from unittest.mock import patch

from ingestion.upload_raw_data import upload_raw_data

with patch("ingestion.upload_raw_data.upload_file") as mock_upload:

    print("TEST 1: First pipeline run")

    mock_upload.return_value = "uploaded"

    upload_raw_data(dry_run=False)

    print("\nTEST 2: Second pipeline run")

    mock_upload.return_value = "skipped"

    upload_raw_data(dry_run=False)