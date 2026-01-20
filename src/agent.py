# src/agent.py

from src.data.loader import DataLoader
from src.data.profiler import DataProfiler
from src.data.preprocessing import Preprocessor
from src.modeling.trainer import ModelTrainer
from src.modeling.risk import RiskAnalyzer
from src.reasoning.evidence import EvidenceBuilder
from src.reasoning.llm_reasoner import LLMReasoner


class DataAnalysisAgent:
    """
    Autonomous data analysis agent that transforms raw customer data
    into actionable business recommendations using ML + LLM reasoning.
    """

    def __init__(self, data_path: str):
        self.data_path = data_path

    def run(self, question: str) -> dict:
        # ---------------- 1. Load data ----------------
        df = DataLoader(self.data_path).load()

        # ---------------- 2. Profile data ----------------
        profile = DataProfiler(df).summarize()

        # ---------------- 3. Preprocess & feature engineering ----------------
        X, y, feature_info = Preprocessor(df).transform()

        # ---------------- 4. Train & select model ----------------
        trainer = ModelTrainer(
            X=X,
            y=y,
            feature_names=feature_info["expanded_features"]
        )
        model_results = trainer.train_and_select()

        # ---------------- 5. Risk segmentation ----------------
        risk_analysis = RiskAnalyzer(
            model=model_results["model"],
            X=X,
            original_df=df
        ).analyze()

        # ---------------- 6. Build evidence ----------------
        evidence = EvidenceBuilder(
            profile=profile,
            model_results=model_results,
            risk_segments=risk_analysis,
            feature_info=feature_info
        ).build()

        # ---------------- 7. LLM reasoning ----------------
        answer = LLMReasoner().reason(
            question=question,
            evidence=evidence
        )

        # ---------------- Final output ----------------
        return {
            "answer": answer,
            "evidence": evidence
        }
