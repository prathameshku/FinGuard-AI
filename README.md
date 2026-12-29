# FinGuard AI – Intelligent Financial Fraud Detection & Investigation Copilot

## Overview

FinGuard AI is an AI-powered financial fraud detection and investigation system designed to identify suspicious financial transactions and assist analysts in understanding potential fraud cases.

The project combines Machine Learning and Generative AI to detect fraudulent transactions, analyze suspicious patterns, and generate human-readable explanations to support faster and more informed investigations.

## Key Features

- **Fraud Detection:** Identifies potentially fraudulent financial transactions using Machine Learning.
- **Risk Scoring:** Assigns risk scores to transactions based on suspicious patterns.
- **AI-Powered Investigation:** Uses Generative AI to explain why a transaction may be suspicious.
- **Transaction Analysis:** Analyzes transaction details and relevant patterns.
- **Investigation Assistant:** Helps analysts understand fraud alerts through natural-language explanations.
- **REST API:** Provides backend services for transaction analysis and fraud detection.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Machine Learning | Scikit-learn |
| Data Processing | Pandas, NumPy |
| Generative AI | LLMs, Prompt Engineering |
| Backend | FastAPI |
| Database | PostgreSQL |
| API Testing | Postman |
| Development | Jupyter Notebook, VS Code |
| Version Control | Git, GitHub |

## System Workflow

1. Receive financial transaction data.
2. Clean and preprocess transaction information.
3. Apply a trained Machine Learning model.
4. Predict whether a transaction is potentially fraudulent.
5. Generate a risk assessment.
6. Use Generative AI to explain suspicious transactions.
7. Present investigation insights through the backend API.

## Project Structure

```text
FinGuard-AI/
│
├── data/
├── notebooks/
├── models/
├── app/
├── tests/
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

**1. Clone the repository**

```bash
git clone https://github.com/prathameshku/FinGuard-AI.git
```

**2. Navigate to the project directory**

```bash
cd FinGuard-AI
```

**3. Create a virtual environment**

```bash
python -m venv .venv
```

**4. Activate the virtual environment**

Windows:

```bash
.venv\Scripts\activate
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

## Project Objectives

- Improve financial fraud detection using Machine Learning.
- Reduce manual effort in fraud investigation.
- Provide understandable explanations for suspicious transactions.
- Explore the integration of Generative AI with traditional ML systems.
- Build a practical AI-powered financial investigation solution.

## Future Enhancements

- Real-time transaction monitoring.
- Advanced fraud detection models.
- RAG-based financial investigation knowledge assistant.
- Interactive fraud analytics dashboard.
- Model performance monitoring.
- Cloud deployment.

## Author

**Prathamesh Kulkarni**

BE Computer Engineering (AI & ML)

GitHub: [@prathameshku](https://github.com/prathameshku)

LinkedIn: [Prathamesh Kulkarni](https://linkedin.com/in/prathamesh-kulkarni)

---

*FinGuard AI – Making Financial Fraud Detection Smarter with Machine Learning and Generative AI.*
