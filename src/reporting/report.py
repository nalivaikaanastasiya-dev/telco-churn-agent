# src/reporting/report.py

from datetime import datetime
import pandas as pd


class ReportGenerator:
    """
    Generates a structured analytical report based on agent evidence
    and LLM reasoning output.
    """

    def __init__(self, evidence: dict, answer: str, question: str):
        self.evidence = evidence
        self.answer = answer
        self.question = question
        self.generated_at = datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")

    def generate_markdown(self) -> str:
        sections = [
            self._header(),
            self._executive_summary(),
            self._data_overview(),
            self._model_performance(),
            self._risk_segmentation(),
            self._key_drivers(),
            self._recommendations(),
            self._limitations(),
        ]
        return "\n\n".join(sections)

    # ---------------- Sections ----------------

    def _header(self) -> str:
        return (
            "# Customer Churn Analysis Report\n\n"
            f"**Generated at:** {self.generated_at}\n\n"
            f"**Business question:** {self.question}\n\n"
            "---"
        )

    def _executive_summary(self) -> str:
        return (
            "## Executive Summary\n\n"
            f"{self.answer}\n"
        )

    def _data_overview(self) -> str:
        overview = self.evidence.get("data_overview", {})
        dist = overview.get("target_distribution", {})

        churn_rate = overview.get("churn_rate", None)
        churn_rate_str = f"{float(churn_rate) * 100:.1f}%" if churn_rate is not None else "N/A"

        return (
            "## Data Overview\n\n"
            f"- Total customers: **{overview.get('rows', 'N/A')}**\n"
            f"- Churned: **{dist.get('churned', 'N/A')}**\n"
            f"- Retained: **{dist.get('retained', 'N/A')}**\n"
            f"- Overall churn rate: **{churn_rate_str}**\n"
        )

    def _model_performance(self) -> str:
        perf = self.evidence.get("model_performance", {})
        roc_auc = perf.get("roc_auc", None)
        roc_auc_str = f"{float(roc_auc):.3f}" if roc_auc is not None else "N/A"

        bench = perf.get("benchmarks", [])
        if bench:
            df = pd.DataFrame(bench)
            bench_md = df.to_markdown(index=False)
        else:
            bench_md = "_No benchmarks available._"

        return (
            "## Model Performance\n\n"
            f"- Selected model: **{perf.get('selected_model', 'N/A')}**\n"
            f"- ROC-AUC: **{roc_auc_str}**\n\n"
            "Benchmarks:\n\n"
            f"{bench_md}\n"
        )

    def _risk_segmentation(self) -> str:
        risk = self.evidence.get("risk_analysis", {})
        segments = risk.get("all_segments", [])

        if not segments:
            return "## Risk Segmentation\n\n_No risk segmentation available._"

        df = pd.DataFrame(segments).copy()
        # Pretty formatting
        df["share"] = df["customers"] / df["customers"].sum()
        df["avg_churn_probability"] = (df["avg_churn_probability"] * 100).round(1).astype(str) + "%"
        df["actual_churn_rate"] = (df["actual_churn_rate"] * 100).round(1).astype(str) + "%"
        df["share"] = (df["share"] * 100).round(1).astype(str) + "%"

        df = df.rename(
            columns={
                "risk_bucket": "Segment",
                "customers": "Customers",
                "share": "Share",
                "avg_churn_probability": "Avg Churn Prob",
                "actual_churn_rate": "Actual Churn Rate",
            }
        )

        return (
            "## Risk Segmentation\n\n"
            f"{df.to_markdown(index=False)}\n\n"
            "> Recommendation: Prioritize high-risk customers, monitor medium-risk, maintain engagement with low-risk.\n"
        )

    def _key_drivers(self) -> str:
        drivers = self.evidence.get("key_churn_drivers", [])
        if not drivers:
            return "## Key Churn Drivers\n\n_No drivers available._"

        df = pd.DataFrame(drivers).copy()

        # Normalize
        if "coefficient" in df.columns:
            df = df.rename(columns={"coefficient": "Impact"})
        elif "importance" in df.columns:
            df = df.rename(columns={"importance": "Impact"})
        else:
            df["Impact"] = None

        df = df.rename(columns={"feature": "Feature"})
        df = df[["Feature", "Impact"]].head(10)

        return (
            "## Key Churn Drivers\n\n"
            f"{df.to_markdown(index=False)}\n\n"
            "> Interpretation: Drivers reflect model associations (not causation).\n"
        )

    def _recommendations(self) -> str:
        return (
            "## Recommendations\n\n"
            "The recommendations below are derived from the evidence and the LLM answer above.\n"
        )

    def _limitations(self) -> str:
        return (
            "## Assumptions & Limitations\n\n"
            "- The analysis is based on historical data; future behavior may differ.\n"
            "- Feature impact reflects model behavior, not causal relationships.\n"
            "- Recommendations should be validated via controlled business experiments.\n"
        )
