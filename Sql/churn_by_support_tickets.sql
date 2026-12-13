SELECT
    support_tickets_90d,
    COUNT(*) AS customers,
    SUM(churn = 1) AS churned,
    ROUND(AVG(churn) * 100, 2) AS churn_rate_percent
FROM churn_analysis
GROUP BY support_tickets_90d
ORDER BY support_tickets_90d;