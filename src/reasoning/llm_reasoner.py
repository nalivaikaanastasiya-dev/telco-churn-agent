# src/reasoning/llm_reasoner.py

import json
import os

from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


class LLMReasoner:
    def __init__(self, model: str = "gpt-4o-mini", temperature: float = 0.2):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.model = model
        self.temperature = temperature

    def reason(self, question: str, evidence: dict) -> str:
        system_prompt = self._build_system_prompt()
        user_prompt = self._build_user_prompt(question, evidence)

        response = self.client.chat.completions.create(
            model=self.model,
            temperature=self.temperature,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        )

        return response.choices[0].message.content

    def _build_system_prompt(self) -> str:
        return (
            "You are a senior business analyst specializing in customer retention.\n"
            "You MUST base all conclusions strictly on the provided evidence.\n"
            "You are NOT allowed to introduce external knowledge or assumptions.\n\n"
            "Your task is to:\n"
            "1. Interpret the evidence relevant to the business question\n"
            "2. Identify key business risks\n"
            "3. Propose actionable, data-backed recommendations\n\n"
            "Rules:\n"
            "- Always reference numbers from the evidence when you mention metrics\n"
            "- Do not speculate beyond the data\n"
            "- Be concise, structured, and business-oriented\n"
            "- IMPORTANT: Do NOT always repeat overall churn / dataset summary.\n"
            "  Mention overall churn rate (and churned/retained counts) ONLY if it directly helps answer the question.\n"
            "  Otherwise, start with the most question-relevant findings.\n"
        )


    def _build_user_prompt(self, question: str, evidence: dict) -> str:
        return (
            "BUSINESS QUESTION:\n"
            f"{question}\n\n"
            "EVIDENCE (single source of truth):\n"
            f"{json.dumps(evidence, indent=2)}\n\n"
            "INSTRUCTIONS:\n"
            "- Answer the business question.\n"
            "- Explicitly reference evidence values.\n"
            "- When describing 'key drivers', convert encoded feature names into marketer-friendly language.\n"
            "  Examples:\n"
            "  - 'TotalCharges_20.15' -> 'customers with very low TotalCharges (likely early-lifecycle / short tenure)'\n"
            "  - 'MonthlyCharges_80.5' -> 'customers with higher MonthlyCharges'\n"
            "  - 'customerID_XXXX' -> 'non-actionable identifier (model artifact)'\n"
            "- NEVER recommend changing price specifically to '$20.15' or similar based on encoded features.\n"
            "- Structure the response as:\n"
            "  1. Key findings\n"
            "  2. Risk assessment\n"
            "  3. Recommendations\n"
        )
