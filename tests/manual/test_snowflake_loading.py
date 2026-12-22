from pathlib import Path

import pandas as pd

data = {
    "order_id": [1, 2, 3],
    "amount": [25.50, 40.00, 15.75],
    "status": ["delivered", "delivered", "cancelled"]
}

df = pd.DataFrame(data)

file_path = Path("data/test_snowflake.parquet")

file_path.parent.mkdir(parents=True, exist_ok=True)

df.to_parquet(file_path, index=False)

print(f"File created: {file_path}")
print(f"Total rows: {len(df)}")
print(df)