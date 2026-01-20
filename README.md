📊 Customer Churn Analysis Agent

An end-to-end AI-powered customer churn analysis system that combines:

classical machine learning (Logistic Regression, Random Forest)

automated risk segmentation

business-friendly visual analytics

LLM-based reasoning for actionable recommendations

Built with Python + Streamlit + scikit-learn + OpenAI.

🚀 What this project does

This agent answers business questions about customer churn, for example:

What are the strongest predictors of churn?

Which customers are at highest risk and why?

What retention actions should we prioritize?

It:

Loads and profiles customer data

Trains and selects a churn prediction model

Segments customers into low / medium / high risk

Builds structured evidence (tables + charts)

Uses an LLM to generate data-backed business insights

Generates a downloadable executive-ready report

🧠 Architecture Overview

src/
├── agent.py                # Orchestrates the full analysis pipeline
├── data/
│   ├── loader.py           # Data loading
│   ├── profiler.py         # Data overview & statistics
│   └── preprocessing.py   # Feature engineering
├── modeling/
│   ├── trainer.py          # Model training & selection
│   └── risk.py             # Risk segmentation logic
├── reasoning/
│   ├── evidence.py         # Structured evidence builder
│   └── llm_reasoner.py     # LLM-based business reasoning
├── reporting/
│   └── report.py           # Markdown report generator
└── interface.py            # Streamlit UI

🖥️ User Interface

Built with Streamlit, the UI provides:

Natural-language question input

Fast responses after first run (cached analysis)

Clear tabs:

Answer (LLM reasoning)

Structured Evidence (tables + charts)

Downloadable Report

Business-friendly visualizations:

Risk segmentation

Churn probability vs actual churn

Key churn drivers

⚡ Performance & UX

First run: slower (data + model + risk + evidence built)

Next questions: fast (reuse cached analysis, only LLM runs)

This mirrors real production analytics systems.

🛠️ Installation
1. Clone the repository

git clone https://github.com/your-username/customer-churn-agent.git
cd customer-churn-agent

2. Create virtual environment

python -m venv venv

Activate it:

Windows

venv\Scripts\activate

macOS / Linux

source venv/bin/activate

3. Install dependencies
pip install -r requirements.txt

🔐 Environment variables

This project uses the OpenAI API.

Create .env file
cp .env.example .env


Then edit .env and add your key:

OPENAI_API_KEY=your_api_key_here


❗ Never commit .env to GitHub

▶️ Run the app
streamlit run src/interface.py


The app will open automatically in your browser.

📄 Generated Report

The agent can generate a Markdown report containing:

Executive summary

Risk segmentation

Key churn drivers

Model performance

Actionable recommendations

Assumptions & limitations

Ready to be shared with:

marketing

product

leadership

🤖 How much “AI” is here?

Approximate breakdown:

ML / data science: ~60%

LLM reasoning (AI): ~25%

Visualization & UX: ~15%

The LLM does not replace analytics — it interprets evidence, just like a senior analyst.

⚠️ Assumptions & Limitations

Based on historical data

Feature importance ≠ causation

Customer IDs may appear as predictors (dataset artifact)

Recommendations should be validated via A/B tests

📌 Use cases

Marketing retention strategy

Product pricing analysis

Executive churn reporting

AI + analytics portfolio project

🧭 Ethics & Responsible AI

See ETHICS.md
 for:

data usage principles

model limitations

responsible deployment guidance

⭐ Why this project matters

This is not a toy notebook.
It demonstrates:

production-style ML pipelines

LLMs used responsibly (reasoning, not hallucination)

real business framing

strong UX for non-technical users