SELECT
    contract_type,
    COUNT(*) AS customers,
    SUM(churn = 1) AS churned,
    ROUND(AVG(churn) * 100, 2) AS churn_rate_percent
FROM churn_analysis
GROUP BY contract_type
ORDER BY churn_rate_percent DESC;