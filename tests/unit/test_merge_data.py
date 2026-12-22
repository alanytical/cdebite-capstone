
import unittest

import pandas as pd

from ingestion.postgres_ingestion import merge_data


class TestMergeData(unittest.TestCase):

    def test_merge_records(self):

        existing_df = pd.DataFrame({
            "order_id": [1, 2],
            "status": ["delivered", "preparing"]
        })

        new_df = pd.DataFrame({
            "order_id": [2, 3],
            "status": ["delivered", "placed"]
        })

        result = merge_data(
            existing_df,
            new_df,
            "order_id"
        )

        expected = pd.DataFrame({
            "order_id": [1, 2, 3],
            "status": ["delivered", "delivered", "placed"]
        })

        pd.testing.assert_frame_equal(
            result.reset_index(drop=True),
            expected
        )

    def test_repeated_records(self):

        existing_df = pd.DataFrame({
            "order_id": [1, 2],
            "status": ["delivered", "placed"]
        })

        result = merge_data(
            existing_df,
            existing_df,
            "order_id"
        )

        pd.testing.assert_frame_equal(
            result.reset_index(drop=True),
            existing_df
        )

    def test_no_new_records(self):

        existing_df = pd.DataFrame({
            "order_id": [1, 2],
            "status": ["delivered", "placed"]
        })

        new_df = existing_df.iloc[0:0].copy()

        result = merge_data(
            existing_df,
            new_df,
            "order_id"
        )

        pd.testing.assert_frame_equal(
            result.reset_index(drop=True),
            existing_df
        )


if __name__ == "__main__":
    unittest.main()
