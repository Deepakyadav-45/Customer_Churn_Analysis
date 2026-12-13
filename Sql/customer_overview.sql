SELECT
    COUNT(*) AS total_customers,
    SUM(churn = 1) AS churned,
    SUM(churn = 0) AS retained
FROM churn_analysis;
