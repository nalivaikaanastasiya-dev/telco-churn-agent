# interface.py

import streamlit as st
import pandas as pd
import altair as alt

from src.agent import DataAnalysisAgent
from src.reporting.report import ReportGenerator
from src.reasoning.llm_reasoner import LLMReasoner

# -------------------- Page configuration --------------------
st.set_page_config(page_title="Customer Churn Agent", layout="wide")

st.title("📊 Customer Churn Analysis Agent")
st.markdown(
    "Enter a business question about your customers, and the agent will analyze the data, "
    "train a model, and provide **structured recommendations**.\n\n"
    "⚡ Tip: The **first run** builds the analysis (can be slower). Next questions reuse the analysis and are much faster."
)

question = st.text_input("Enter your business question:")

# ---------- Helpers ----------
RISK_COLOR_SCALE_DARK = alt.Scale(
    domain=["low", "medium", "high"],
    range=["#2e7d32", "#ef6c00", "#c62828"],  # green / orange / red
)


def simplify_driver_name(raw_feature: str) -> str:
    # Make driver names marketer-friendly
    if raw_feature.startswith("TotalCharges_"):
        val = raw_feature.split("_", 1)[1]
        return f"TotalCharges ≈ ${val}"
    if raw_feature.startswith("MonthlyCharges_"):
        val = raw_feature.split("_", 1)[1]
        return f"MonthlyCharges ≈ ${val}"
    if raw_feature.startswith("tenure_"):
        val = raw_feature.split("_", 1)[1]
        return f"Tenure ≈ {val} months"
    if raw_feature.startswith("customerID_"):
        return "Specific customer (ID)"
    return raw_feature


def pct(x: float) -> float:
    return round(float(x) * 100.0, 1)


# -------------------- Run --------------------
if st.button("Analyze"):
    if question.strip() == "":
        st.warning("Please enter a question!")
        st.stop()

    agent = DataAnalysisAgent(data_path="data/raw/telco_churn.csv")

    # 1) Build evidence once (slow) and cache it
    if "cached_evidence" not in st.session_state:
        with st.spinner("Building analysis (data + model + risk + evidence)..."):
            try:
                # First run: build everything
                result = agent.run(question)
            except Exception as e:
                st.error(f"An error occurred: {e}")
                st.stop()

        evidence = result.get("evidence", {})
        answer = result.get("answer", "No answer available")

        # cache evidence for next questions
        st.session_state.cached_evidence = evidence

    else:
        # 2) Reuse cached evidence (fast) and only ask LLM
        evidence = st.session_state.cached_evidence
        with st.spinner("Answering using cached analysis..."):
            try:
                answer = LLMReasoner().reason(question=question, evidence=evidence)
            except Exception as e:
                st.error(f"LLM error: {e}")
                st.stop()

    tabs = st.tabs(["Answer", "Structured Evidence", "Download Report"])

    # -------------------- Tab 1: Answer --------------------
    with tabs[0]:
        st.subheader("✅ Agent Answer (LLM reasoning)")
        st.write(answer)

    # -------------------- Tab 2: Structured Evidence --------------------
    with tabs[1]:
        st.subheader("📑 Structured Evidence (Marketing-friendly)")

        if not evidence:
            st.info("No evidence data available to display.")
            st.stop()

        # ---- Data Overview (table) ----
        st.markdown("## Data Overview")
        overview = evidence.get("data_overview", {})
        df_overview = pd.DataFrame(
            [
                {"Metric": "Total Customers", "Value": overview.get("rows", None)},
                {"Metric": "Churned", "Value": overview.get("target_distribution", {}).get("churned", None)},
                {"Metric": "Retained", "Value": overview.get("target_distribution", {}).get("retained", None)},
                {"Metric": "Churn Rate", "Value": f"{pct(overview.get('churn_rate', 0))}%"},
            ]
        )
        st.table(df_overview)

        st.divider()

        # ---- Risk Segmentation (table + charts) ----
        st.markdown("## Risk Segmentation")
        risk = evidence.get("risk_analysis", {})
        segments = risk.get("all_segments", [])
        if segments:
            df_risk = pd.DataFrame(segments).copy()
            df_risk["risk_bucket"] = df_risk["risk_bucket"].astype(str)

            # table for humans (percent formatting)
            df_risk_table = df_risk[["risk_bucket", "customers", "avg_churn_probability", "actual_churn_rate"]].copy()
            df_risk_table.rename(
                columns={
                    "risk_bucket": "Segment",
                    "customers": "Customers",
                    "avg_churn_probability": "Avg churn probability",
                    "actual_churn_rate": "Actual churn rate",
                },
                inplace=True,
            )
            df_risk_table["Avg churn probability"] = df_risk_table["Avg churn probability"].apply(lambda x: f"{pct(x)}%")
            df_risk_table["Actual churn rate"] = df_risk_table["Actual churn rate"].apply(lambda x: f"{pct(x)}%")
            st.table(df_risk_table)

            st.caption("Interpretation: Prioritize high-risk, monitor medium-risk, maintain engagement with low-risk.")

            # --- Chart 1: Customers per segment ---
            st.markdown("### Customers by segment")
            chart_customers = (
                alt.Chart(df_risk)
                .mark_bar()
                .encode(
                    x=alt.X("customers:Q", title="Customers"),
                    y=alt.Y("risk_bucket:N", title="Segment", sort=["high", "medium", "low"]),
                    color=alt.Color("risk_bucket:N", scale=RISK_COLOR_SCALE_DARK, legend=None),
                    tooltip=[
                        alt.Tooltip("risk_bucket:N", title="Segment"),
                        alt.Tooltip("customers:Q", title="Customers"),
                    ],
                )
                .properties(height=160)
            )
            st.altair_chart(chart_customers, use_container_width=True)

            # --- Chart 2: Avg probability vs Actual churn (percent) ---
            st.markdown("### Churn probability vs actual churn (by segment)")
            df_risk_long = df_risk.melt(
                id_vars=["risk_bucket", "customers"],
                value_vars=["avg_churn_probability", "actual_churn_rate"],
                var_name="metric",
                value_name="value",
            )
            df_risk_long["value_pct"] = df_risk_long["value"].apply(pct)
            df_risk_long["metric_label"] = df_risk_long["metric"].map(
                {
                    "avg_churn_probability": "Avg churn probability",
                    "actual_churn_rate": "Actual churn rate",
                }
            )

            chart_rates = (
                alt.Chart(df_risk_long)
                .mark_bar()
                .encode(
                    x=alt.X("value_pct:Q", title="Percent (%)"),
                    y=alt.Y("risk_bucket:N", title="Segment", sort=["high", "medium", "low"]),
                    color=alt.Color("risk_bucket:N", scale=RISK_COLOR_SCALE_DARK, legend=None),
                    column=alt.Column("metric_label:N", title=""),
                    tooltip=[
                        alt.Tooltip("risk_bucket:N", title="Segment"),
                        alt.Tooltip("metric_label:N", title="Metric"),
                        alt.Tooltip("value_pct:Q", title="Percent", format=".1f"),
                    ],
                )
                .properties(height=180)
            )
            st.altair_chart(chart_rates, use_container_width=True)
        else:
            st.info("No risk segmentation data available.")

        st.divider()

        # ---- Key Churn Drivers (table + chart) ----
        st.markdown("## Key Churn Drivers")
        drivers = evidence.get("key_churn_drivers", [])
        if drivers:
            df_drivers = pd.DataFrame(drivers).copy()

            # normalize column name
            if "coefficient" in df_drivers.columns:
                coef_col = "coefficient"
            elif "importance" in df_drivers.columns:
                coef_col = "importance"
            else:
                coef_col = None

            if coef_col:
                df_drivers["driver"] = df_drivers["feature"].astype(str).apply(simplify_driver_name)
                df_drivers["impact"] = df_drivers[coef_col].astype(float)
                df_top = df_drivers.sort_values("impact", ascending=False).head(10)

                st.table(df_top[["driver", "impact"]].rename(columns={"driver": "Driver", "impact": "Impact"}))

                st.markdown("### Top drivers (visual)")
                chart_drivers = (
                    alt.Chart(df_top)
                    .mark_bar()
                    .encode(
                        x=alt.X("impact:Q", title="Impact (model coefficient)"),
                        y=alt.Y("driver:N", title="", sort="-x"),
                        tooltip=[
                            alt.Tooltip("driver:N", title="Driver"),
                            alt.Tooltip("impact:Q", title="Impact", format=".3f"),
                        ],
                    )
                    .properties(height=320)
                )
                st.altair_chart(chart_drivers, use_container_width=True)

                st.caption(
                    "Note: Coefficients show association in the model (not causation). Higher value = stronger association with churn."
                )
            else:
                st.info("Drivers data present, but no coefficient/importance field found.")
        else:
            st.info("No key drivers available.")

        st.divider()

        # ---- Model Performance (table) ----
        st.markdown("## Model Performance")
        perf = evidence.get("model_performance", {})
        st.write(f"Selected model: **{perf.get('selected_model', 'N/A')}**")
        roc_auc = perf.get("roc_auc", None)
        if roc_auc is not None:
            st.write(f"ROC-AUC: **{float(roc_auc):.3f}**")

        bench = pd.DataFrame(perf.get("benchmarks", []))
        if not bench.empty:
            st.table(bench)

    # -------------------- Tab 3: Download Report --------------------
    with tabs[2]:
        st.subheader("📥 Download Report")
        if evidence and answer:
            report = ReportGenerator(evidence=evidence, answer=answer, question=question)
            report_md = report.generate_markdown()
            st.download_button(
                label="Download Markdown Report",
                data=report_md,
                file_name="churn_report.md",
                mime="text/markdown",
            )
        else:
            st.info("No data available to generate report.")
