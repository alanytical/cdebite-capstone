from ingestion.s3_discovery import discover_files


print("TEST 1: Individual file")

files = discover_files("tests/test_snowflake.parquet")

print(files)
print(f"Files found: {len(files)}")


print("\nTEST 2: Prefix")

files = discover_files("tests/")

print(files)
print(f"Files found: {len(files)}")


print("\nTEST 3: Missing files")

try:
    discover_files("nonexistent_folder/")

except FileNotFoundError as error:
    print(f"Expected failure: {error}")

else:
    raise AssertionError("Discovery should have failed")