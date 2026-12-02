# Customer Churn Prediction & Retention Prioritisation

## Live Application

**Streamlit App:** [Open Retail Demand Forecasting Dashboard](https://akhilleshgammbhir-ar-customer-churn-pre-appstreamlit-app-dp7iob.streamlit.app/)

An end-to-end Data Science and Machine Learning portfolio project that predicts customer churn risk using IBM's public Telco Customer Churn dataset.

## 1. Business Problem

Customer churn occurs when customers stop using a company's services.

A telecommunications company wants to identify customers who are more likely to leave so that its retention team can prioritise outreach.

This project uses machine learning to:
- Analyse customer churn patterns.
- Identify important customer characteristics associated with churn.
- Compare classification models.
- Evaluate model performance.
- Generate customer-level churn risk predictions.
- Demonstrate predictions through an interactive Streamlit application.

## 2. Dataset

**Source:** IBM Telco Customer Churn dataset

- Original records: 7,043 customers
- Original columns: 21
- Target variable: `Churn`
- Prediction task: Binary classification

Dataset links:
- [IBM Source Repository](https://github.com/IBM/telco-customer-churn-on-icp4d)
- [Download CSV](https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv)

The dataset is an educational sample, not live customer data. Review the source repository's licence and terms before reuse.

## 3. Tools & Technologies

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- SQL / SQLite
- Streamlit
- Jupyter Notebook
- VS Code

## 4. Project Workflow

1. Data loading and inspection
2. Data cleaning and preprocessing
3. Exploratory Data Analysis (EDA)
4. Feature preparation
5. Model development
6. Model evaluation and comparison
7. Churn risk prediction
8. SQL-based business analysis
9. Interactive Streamlit application

## 5. Machine Learning Models

Two classification algorithms were evaluated:

- Logistic Regression
- Random Forest Classifier

### Model Comparison

| Metric | Random Forest | Logistic Regression |
|---|---:|---:|
| Accuracy | 76.22% | 73.88% |
| Precision | 53.74% | 50.52% |
| Recall | 74.87% | 78.61% |
| F1-Score | 62.57% | 61.51% |
| ROC-AUC | 83.61% | 84.17% |
| PR-AUC | 63.99% | 63.24% |

**Selected model: Random Forest**

Random Forest was selected based on its higher PR-AUC score.

Logistic Regression achieved slightly higher recall and ROC-AUC, so model selection depends on the business objective and the cost of different prediction errors.

### Random Forest Confusion Matrix

| Result | Customers |
|---|---:|
| True Negatives | 794 |
| False Positives | 241 |
| False Negatives | 94 |
| True Positives | 280 |

## 6. Business Insights & Recommendations

1. Prioritise customers with higher predicted churn probabilities for retention outreach.
2. Use customer characteristics and churn patterns to guide targeted retention strategies.
3. Monitor false positives and missed churners when deciding how to allocate retention resources.
4. Evaluate retention campaigns through controlled experiments before assuming they reduce churn.

## 7. SQL Analysis

SQL queries were executed using SQLite and DB Browser for SQLite.

The analysis includes customer churn metrics and business-oriented segmentation queries.

SQL script: `sql/customer_churn_analysis.sql`

## 8. Interactive Application

The project includes a Streamlit application that accepts customer information and displays a predicted churn probability.

Application file: `app/streamlit_app.py`

To run locally:

```bash
streamlit run app/streamlit_app.py
```
Live Application: https://akhilleshgammbhir-ar-customer-churn-pre-appstreamlit-app-dp7iob.streamlit.app/
GitHub Repository: https://github.com/akhilleshgammbhir-ar/customer-churn-prediction
## 9. Project Structure

```text
customer-churn-prediction/
│
├── app/
│   ├── streamlit_app.py
│   ├── churn_model.joblib
│   └── model_metadata.json
│
├── data/
│   └── Dataset and SQLite database
│
├── notebooks/
│   └── 01_customer_churn_prediction.ipynb
│
├── reports/
│   ├── test_customer_risk_scores.csv
│   └── WRITE_RESULTS_HERE.md
│
├── sql/
│   └── customer_churn_analysis.sql
│
├── README.md
└── requirements.txt
```

## 10. Limitations

- The dataset is historical and educational.
- Model predictions indicate risk, not certainty.
- The analysis identifies associations, not proven causes of churn.
- The 0.50 probability threshold is illustrative and should be evaluated against business costs and outreach capacity.
- Performance on new customer populations may differ from the reported test results.

## 11. Future Improvements

- Hyperparameter optimisation
- Probability calibration and threshold tuning
- Explainability using SHAP
- Model monitoring and performance tracking
- Improve deployment reliability, monitoring and model maintenance.
- Evaluation using newer customer data

---

**Project Category:** Data Science / Machine Learning  
**Problem Type:** Binary Classification  
**Status:** Completed — GitHub repository published and Streamlit application deployed and tested.
