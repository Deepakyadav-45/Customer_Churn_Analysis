SELECT
    payment_method,
    COUNT(*) AS customers,
    SUM(churn = 1) AS churned,
    ROUND(AVG(churn) * 100, 2) AS churn_rate_percent
FROM churn_analysis
GROUP BY payment_method
ORDER BY churn_rate_percent DESC;