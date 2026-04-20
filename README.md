# 🤖 AI Data Analyst Agent (LLM-Powered System)

Transform natural language into actionable data insights.

---

## 🚀 Overview

This project is an AI-powered data analyst agent that allows users to query datasets using plain English. The system leverages Large Language Models (LLMs) to convert user queries into executable Python (Pandas) code, enabling automated data analysis, insight generation, and visualization.

---

## 🎯 Key Features

* 🧠 Natural Language → Python Code (Pandas execution)
* 📊 Automated Data Analysis & Insight Generation
* 🔄 Robust Output Handling (code cleaning, validation, retry logic)
* ⚙️ Model-Agnostic Design (supports local & API-based LLMs)
* 🌐 Interactive UI using Streamlit *(in progress)*
* 📈 Automated Graph Generation *(in progress)*

---

## 🏗️ System Architecture

User Query → LLM → Code Generation → Code Cleaning → Safe Execution → Result/Visualization

---

## 🛠️ Tech Stack

* **Language:** Python
* **Data Processing:** Pandas
* **LLM Integration:** Local & API-based models
* **UI:** Streamlit
* **Visualization:** Matplotlib

---

## 🧠 Engineering Highlights

* Designed a **model-agnostic architecture** to support both lightweight local models and high-performance cloud LLMs.
* Implemented **prompt engineering strategies** to enforce structured and executable code generation.
* Built a **code validation and sanitization pipeline** to handle LLM inconsistencies (markdown removal, indentation fixes, unsafe code filtering).
* Developed **error handling and retry mechanisms** to improve reliability of generated outputs.

---

## 📂 Project Structure

```
ai-data-agent/
│── app.py              # Main application
│── data.csv            # Sample dataset
│── requirements.txt    # Dependencies
│── README.md           # Documentation
```

---

## ▶️ How to Run Locally

### 1. Clone the repository

```
git clone https://github.com/your-username/ai-data-agent.git
cd ai-data-agent
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

### 3. Run the application

```
streamlit run app.py
```

---

## 🌐 Live Demo

👉 *Coming soon* (Streamlit deployment in progress)

---

## 🔄 Current Improvements (Ongoing)

* Streamlit-based interactive UI
* Automated data visualization (charts)
* Retry mechanism for failed LLM outputs
* API-based LLM fallback for cloud deployment

---

## 📌 Example Queries

* "What is the average transaction amount?"
* "Show fraud trend over time"
* "Plot monthly sales distribution"

---

## ⚠️ Challenges & Learnings

* Handling unreliable LLM outputs and enforcing structured responses
* Designing safeguards for safe code execution
* Balancing performance with lightweight local models
* Building a scalable, model-agnostic system

---

## 🚀 Future Scope

* Multi-agent architecture (analysis, visualization, QA)
* Advanced anomaly detection
* Support for multiple datasets
* Deployment-ready production pipeline

---

## 🤝 Connect

If you found this project interesting or have suggestions, feel free to connect!

---
