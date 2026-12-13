SELECT
    CASE WHEN churn = 1 THEN 'Churned' ELSE 'Retained' END AS customer_status,
    COUNT(*) AS customers,
    ROUND(AVG(tenure_months), 1) AS avg_tenure_months,
    ROUND(AVG(monthly_charges), 2) AS avg_monthly_charges,
    ROUND(AVG(satisfaction_score), 2) AS avg_satisfaction,
    ROUND(AVG(support_tickets_90d), 2) AS avg_support_tickets,
    ROUND(AVG(usage_change_pct), 2) AS avg_usage_change_pct
FROM churn_analysis
GROUP BY churn
ORDER BY churn DESC;