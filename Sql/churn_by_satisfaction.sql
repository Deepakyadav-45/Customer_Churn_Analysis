SELECT
    satisfaction_score,
    COUNT(*) AS customers,
    SUM(churn = 1) AS churned,
    ROUND(AVG(churn) * 100, 2) AS churn_rate_percent
FROM churn_analysis
GROUP BY satisfaction_score
ORDER BY satisfaction_score;