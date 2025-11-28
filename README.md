# Loan Approval Prediction - Machine Learning API

This project provides a **machine learning model** and a **FastAPI web service** that predicts whether a loan application is likely to be approved. It supports **two input formats**:

- **Single JSON loan application**
- **Batch CSV file upload**

The project includes:
- Data preprocessing
- Exploratory data analysis (EDA)
- Model training, tuning, and selection
- Exported best model (`.pkl`)
- A production-ready FastAPI service
- Example JSON and CSV templates

---

## Features

### Machine Learning Pipeline
- Numeric and categorical feature processing
- Grid search model tuning (Logistic Reression, Decision Tree, KNN, etc.)
- Metrics tracked: F1, ROC-AUC, accuracy, precision, recall
- Best model automatically exported with `joblib`

### API Features
- `/predict` (single prediction via JSON)
- `/predict_csv` (batch prediction via CSV upload)
- Schema validation using Pydantic
- Predicts both **label** and **approval probability**

---

