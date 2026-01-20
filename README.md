# 📊 Customer Churn Analysis Agent

An **end-to-end AI-powered analytics application** that transforms raw customer data into  
**actionable business insights** using machine learning, risk segmentation, and LLM-based reasoning.

The project is designed for **business stakeholders** (marketing, retention, product teams)  
and provides a **fast interactive UI**, **explainable evidence**, and a **downloadable report**.

---

## 🚀 Key Features

- 📈 **Churn prediction model** (Logistic Regression / Random Forest)
- 🎯 **Risk segmentation** (low / medium / high churn risk)
- 📊 **Marketing-friendly tables & charts**
- 🧠 **LLM-based business reasoning** grounded strictly in model evidence
- 📑 **Auto-generated analytical report** (Markdown)
- ⚡ **Cached analysis** for fast UX after first run
- 🖥️ **Interactive Streamlit interface**

---

## 🖥️ User Interface Preview

### Ask a business question
![Ask a question](assets/screenshots/ui-question.png)

### AI-generated answer
![Agent answer](assets/screenshots/ui-answer.png)

### Structured evidence & risk analysis
![Structured evidence](assets/screenshots/ui-evidence.png)

### Downloadable business report
![Download report](assets/screenshots/ui-report-download.png)

---

## 🧠 How It Works

1. **Load & profile data**
2. **Preprocess and engineer features**
3. **Train & select the best ML model**
4. **Segment customers by churn risk**
5. **Build structured evidence**
6. **Use an LLM to answer business questions**
7. **Generate a downloadable report**

The **ML pipeline runs once** and is cached.  
Each new question only triggers **LLM reasoning**, making the app fast and responsive.

---

## 🛠️ Tech Stack

- **Python**
- **Pandas / NumPy**
- **Scikit-learn**
- **Streamlit**
- **Altair**
- **OpenAI API**
- **Markdown reports**

---

## ▶️ How to Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/telco-churn-agent.git
cd telco-churn-agent

### 2. Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
# source venv/bin/activate  # macOS/Linux

### 3. Install dependencies

```bash
pip install -r requirements.txt

### 4. Configure environment variables

```bash
cp .env.example .env

Add your OpenAI API key to .env:

```bash
OPENAI_API_KEY=your_api_key_here

### 5. Run the app

```bash
streamlit run interface.py

📑 **Example Business Questions**

*What features are the strongest predictors of churn?*

*Which customers should we prioritize for retention?*

*How can we improve retention among short-term contracts?*

⚖️ **Ethics & Responsible AI**

This project follows responsible AI principles:

No personal decisions without human oversight

Clear separation between **correlation** and **causation**

Transparency of model limitations

See ETHICS.md for details.

📌 **Disclaimer**

This project is for educational and portfolio purposes.
Insights should be validated with real business experiments before production use.

👤 **Author: Anastasiya Nalivaika**

Built as a **final portfolio project** demonstrating:

ML engineering

Business analytics

AI reasoning

Product-oriented thinking
```bash
git clone https://github.com/<your-username>/telco-churn-agent.git
cd telco-churn-agent
