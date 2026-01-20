# src/data/profiler.py

import pandas as pd


class DataProfiler:
    def __init__(self, df: pd.DataFrame, target_col: str = "Churn"):
        self.df = df
        self.target_col = target_col

    def summarize(self) -> dict:
        profile = {}

        profile["n_rows"] = len(self.df)
        profile["n_columns"] = self.df.shape[1]
        profile["target"] = self.target_col

        profile["churn_rate"] = float(self.df[self.target_col].mean())

        numeric_features = self.df.select_dtypes(include=["int64", "float64"]) \
                                  .drop(columns=[self.target_col], errors="ignore") \
                                  .columns.tolist()

        categorical_features = self.df.select_dtypes(include=["object", "category"]) \
                                       .columns.tolist()

        profile["features"] = {
            "numeric": numeric_features,
            "categorical": categorical_features
        }

        profile["missing_values"] = {
            col: int(self.df[col].isnull().sum())
            for col in self.df.columns
            if self.df[col].isnull().sum() > 0
        }

        profile["target_distribution"] = {
            "churned": int(self.df[self.target_col].sum()),
            "retained": int((self.df[self.target_col] == 0).sum())
        }

        return profile

