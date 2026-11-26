-- Customer Churn Prediction | SQL analysis
-- Recommended: SQLite. Import the raw CSV as a table named telco_churn.
-- Do not include customerID as a predictive feature.

-- 1. Overall churn rate
SELECT COUNT(*) AS total_customers,
       SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS churned_customers,
       ROUND(100.0 * SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS churn_rate_pct
FROM telco_churn;

-- 2. Churn by contract
SELECT Contract, COUNT(*) AS customers,
       SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END) AS churned,
       ROUND(100.0 * SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END)/COUNT(*),2) AS churn_rate_pct
FROM telco_churn GROUP BY Contract ORDER BY churn_rate_pct DESC;

-- 3. Churn by internet service
SELECT InternetService, COUNT(*) AS customers,
       ROUND(100.0 * SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END)/COUNT(*),2) AS churn_rate_pct
FROM telco_churn GROUP BY InternetService ORDER BY churn_rate_pct DESC;

-- 4. Churn by tenure band
SELECT CASE WHEN tenure <= 12 THEN '0-12 months'
            WHEN tenure <= 24 THEN '13-24 months'
            WHEN tenure <= 48 THEN '25-48 months'
            ELSE '49-72 months' END AS tenure_band,
       COUNT(*) AS customers,
       ROUND(100.0 * SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END)/COUNT(*),2) AS churn_rate_pct
FROM telco_churn GROUP BY tenure_band
ORDER BY MIN(tenure);

-- 5. Churn by payment method
SELECT PaymentMethod, COUNT(*) AS customers,
       ROUND(100.0 * SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END)/COUNT(*),2) AS churn_rate_pct
FROM telco_churn GROUP BY PaymentMethod ORDER BY churn_rate_pct DESC;

-- 6. Churn by technical support subscription
SELECT TechSupport, COUNT(*) AS customers,
       ROUND(100.0 * SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END)/COUNT(*),2) AS churn_rate_pct
FROM telco_churn GROUP BY TechSupport ORDER BY churn_rate_pct DESC;

-- 7. Monthly charge bands and churn
SELECT CASE WHEN MonthlyCharges < 35 THEN 'Under 35'
            WHEN MonthlyCharges < 70 THEN '35-69.99'
            WHEN MonthlyCharges < 100 THEN '70-99.99'
            ELSE '100+' END AS monthly_charge_band,
       COUNT(*) AS customers,
       ROUND(100.0 * SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END)/COUNT(*),2) AS churn_rate_pct
FROM telco_churn GROUP BY monthly_charge_band;

-- 8. High-value churned customer snapshot (descriptive, not predicted risk)
SELECT customerID, Contract, tenure, MonthlyCharges, TotalCharges
FROM telco_churn
WHERE Churn='Yes'
ORDER BY MonthlyCharges DESC
LIMIT 25;
