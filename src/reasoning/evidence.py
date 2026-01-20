# src/reasoning/evidence.py

class EvidenceBuilder:
    def __init__(
        self,
        profile: dict,
        model_results: dict,
        risk_segments: dict,
        feature_info: dict
    ):
        self.profile = profile
        self.model_results = model_results
        self.risk_segments = risk_segments
        self.feature_info = feature_info

    def build(self) -> dict:
        evidence = {}

        # ---------------- Data Overview ----------------
        evidence["data_overview"] = {
            "rows": self.profile["n_rows"],
            "churn_rate": round(self.profile["churn_rate"], 3),
            "target_distribution": self.profile["target_distribution"]
        }

        # ---------------- Model Performance ----------------
        evidence["model_performance"] = {
            "selected_model": self.model_results["best_model_name"],
            "roc_auc": round(self.model_results["roc_auc"], 3),
            "benchmarks": self.model_results["all_models"]
        }

        # ---------------- Key Drivers ----------------
        evidence["key_churn_drivers"] = self._format_feature_importance(
            self.model_results.get("feature_importance", [])
        )

        # ---------------- Risk Segmentation ----------------
        evidence["risk_analysis"] = {
            "high_risk_segment": self.risk_segments["high_risk_segment"],
            "all_segments": self.risk_segments["segments"]
        }

        # ---------------- Feature Context ----------------
        evidence["feature_context"] = {
            "numeric_features": self.feature_info["numeric_features"],
            "categorical_features": self.feature_info["categorical_features"],
            "total_features_after_encoding": self.feature_info["n_features_total"]
        }

        return evidence

    def _format_feature_importance(self, importance_list):
        """
        Normalize feature importance output for LLM reasoning
        """
        formatted = []

        for item in importance_list:
            entry = {
                "feature": item["feature"]
            }

            if "importance" in item:
                entry["importance"] = round(item["importance"], 4)

            if "coefficient" in item:
                entry["coefficient"] = round(item["coefficient"], 4)

            formatted.append(entry)

        return formatted
