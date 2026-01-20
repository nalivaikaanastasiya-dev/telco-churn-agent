# src/data/loader.py

import pandas as pd


class DataLoader:
    def __init__(self, data_path: str, target_col: str = "Churn"):
        self.data_path = data_path
        self.target_col = target_col

    def load(self) -> pd.DataFrame:
        df = pd.read_csv(self.data_path)

        if self.target_col not in df.columns:
            raise ValueError(f"Target column '{self.target_col}' not found in dataset")

        # Normalize churn target to binary
        if df[self.target_col].dtype == object:
            df[self.target_col] = df[self.target_col].map(
                {"Yes": 1, "No": 0}
            )

        if df[self.target_col].isnull().any():
            raise ValueError("Target column contains null values after mapping")

        return df
