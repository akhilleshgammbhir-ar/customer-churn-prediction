# Customer Churn Prediction — Project Results

## 1. Project Overview

Built a machine learning solution to identify customers who are likely to leave a telecommunications company.

**Dataset:** IBM Telco Customer Churn  
**Original dataset size:** 7,043 rows and 21 columns  
**Target variable:** Churn  
**Models evaluated:** Logistic Regression and Random Forest  
**Selected model:** Random Forest

## 2. Model Evaluation

| Metric | Random Forest | Logistic Regression |
|---|---:|---:|
| Accuracy | 76.22% | 73.88% |
| Precision | 53.74% | 50.52% |
| Recall | 74.87% | 78.61% |
| F1-Score | 62.57% | 61.51% |
| ROC-AUC | 83.61% | 84.17% |
| PR-AUC | 63.99% | 63.24% |

**Selected model:** Random Forest, based on the higher PR-AUC.

## 3. Random Forest Confusion Matrix

- True Negatives: 794
- False Positives: 241
- False Negatives: 94
- True Positives: 280

The model correctly identified 280 customers who churned, while missing 94 actual churners.

## 4. Business Interpretation

- Recall of 74.87% means the model identified approximately 75% of actual churners in the test dataset.
- Precision of 53.74% means approximately 54% of customers flagged as potential churners actually churned.
- The model can help prioritize customer-retention outreach, but predictions should not be treated as certainty.

## 5. Business Recommendations

1. Prioritize customers with high predicted churn probabilities for retention outreach.
2. Evaluate retention offers and customer support interventions using controlled experiments.
3. Adjust the prediction threshold according to the available outreach budget and the relative costs of false positives and missed churners.

## 6. Limitations

- The dataset is an educational sample and may not represent a company's current customers.
- The analysis identifies patterns and associations; it does not establish the causes of churn.
- The 0.50 prediction threshold is illustrative and has not been established as the optimal business threshold.
- Model performance may change when applied to new customer populations or future periods.
- The project uses a historical dataset rather than a live customer data feed.

## 7. Additional Findings to Complete

- Dataset shape after cleaning: To be verified from notebook.
- Missing values handled: To be verified from notebook.
- Overall observed churn rate: To be verified from notebook.
- Highest observed churn segment: To be verified from notebook.
- Top features by permutation importance: To be verified from notebook.

