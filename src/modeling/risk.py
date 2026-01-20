# src/modeling/risk.py

import pandas as pd
import numpy as np


class RiskAnalyzer:
    def __init__(self, model, X, original_df, target_col="Churn"):
        self.model = model
        self.X = X
        self.df = original_df.copy()
        self.target_col = target_col

    def analyze(self) -> dict:
        # Predict churn probability
        churn_proba = self.model.predict_proba(self.X)[:, 1]
        self.df["churn_probability"] = churn_proba

        # Risk buckets
        self.df["risk_bucket"] = pd.qcut(
            churn_proba,
            q=[0, 0.7, 0.9, 1.0],
            labels=["low", "medium", "high"]
        )

        # Aggregate statistics
        segment_stats = (
            self.df
            .groupby("risk_bucket")
            .agg(
                customers=("churn_probability", "count"),
                avg_churn_probability=("churn_probability", "mean"),
                actual_churn_rate=(self.target_col, "mean")
            )
            .reset_index()
        )

        # High-risk segment
        high_risk = segment_stats[
            segment_stats["risk_bucket"] == "high"
        ].iloc[0]

        return {
            "overall": {
                "avg_churn_probability": float(np.mean(churn_proba))
            },
            "segments": segment_stats.to_dict(orient="records"),
            "high_risk_segment": {
                "customers": int(high_risk["customers"]),
                "share_of_customers": float(
                    high_risk["customers"] / len(self.df)
                ),
                "avg_churn_probability": float(
                    high_risk["avg_churn_probability"]
                ),
                "actual_churn_rate": float(
                    high_risk["actual_churn_rate"]
                )
            }
        }
