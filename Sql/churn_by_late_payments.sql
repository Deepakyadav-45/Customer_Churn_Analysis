SELECT
    late_payments_90d,
    COUNT(*) AS customers,
    SUM(churn = 1) AS churned,
    ROUND(AVG(churn) * 100, 2) AS churn_rate_percent
FROM churn_analysis
GROUP BY late_payments_90d
ORDER BY late_payments_90d;