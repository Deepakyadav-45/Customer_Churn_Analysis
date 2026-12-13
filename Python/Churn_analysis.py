from pathlib import Path

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

csv_path = Path(__file__).parent / "churn_synthetic_dataset.csv"
df = pd.read_csv(csv_path)

print("Rows and columns:", df.shape)
print(df.head())
print("\nChurn count:")
print(df["churn"].value_counts().sort_index())



# Calculate overall churn summary

total_customers = len(df)
churned = (df["churn"] == 1).sum()
retained = (df["churn"] == 0).sum()
churn_rate = np.mean(df["churn"]) * 100

print("\nOverall summary:")
print("Total customers:", total_customers)
print("Churned:", churned)
print("Retained:", retained)
print(f"Churn rate: {churn_rate:.2f}%")


# Churn by contract type
contract_summary = (
    df.groupby("contract_type")
    .agg(
        customers=("customer_id", "count"),
        churned=("churn", "sum"),
        churn_rate=("churn", "mean"),
    )
    .reset_index()
)

contract_summary["churn_rate_percent"] = (
    contract_summary["churn_rate"] * 100
)

print("\nChurn by contract type:")
print(contract_summary.round(2))


# churn rate chart of contract type
plt.figure(figsize=(8, 5))

bars = plt.bar(
    contract_summary["contract_type"],
    contract_summary["churn_rate_percent"],
    color="steelblue",
)

plt.title("Churn Rate by Contract Type")
plt.xlabel("Contract Type")
plt.ylabel("Churn Rate (%)")

for bar, rate in zip(bars, contract_summary["churn_rate_percent"]):
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height(),
        f"{rate:.1f}%",
        ha="center",
        va="bottom",
    )

plt.tight_layout()
plt.savefig("churn_by_contract.png")
plt.show()



# churn by internet service
internet_summary = (
    df.groupby("internet_service")
    .agg(
        customers=("customer_id", "count"),
        churned=("churn", "sum"),
        churn_rate=("churn", "mean"),
    )
    .reset_index()
)

internet_summary["churn_rate_percent"] = (
    internet_summary["churn_rate"] * 100
)

print("\nChurn by internet service:")
print(internet_summary.round(2))


# churn rate chart of internet service
plt.figure(figsize=(8, 5))

bars = plt.bar(
    internet_summary["internet_service"],
    internet_summary["churn_rate_percent"],
    color="orange",
)

plt.title("Churn Rate by Internet Service")
plt.xlabel("Internet Service")
plt.ylabel("Churn Rate (%)")

for bar, rate in zip(bars, internet_summary["churn_rate_percent"]):
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height(),
        f"{rate:.1f}%",
        ha="center",
        va="bottom",
    )

plt.tight_layout()
plt.savefig("churn_by_internet_service.png")
plt.show()



# churn by satisfaction score
satisfaction_summary = (
    df.groupby("satisfaction_score")
    .agg(
        customers=("customer_id", "count"),
        churned=("churn", "sum"),
        churn_rate=("churn", "mean"),
    )
    .reset_index()
)

satisfaction_summary["churn_rate_percent"] = (
    satisfaction_summary["churn_rate"] * 100
)

print("\nChurn by satisfaction score:")
print(satisfaction_summary.round(2))


# chart of churn rate by satisfaction score
plt.figure(figsize=(8, 5))

bars = plt.bar(
    satisfaction_summary["satisfaction_score"].astype(str),
    satisfaction_summary["churn_rate_percent"],
    color="seagreen",
)

plt.title("Churn Rate by Satisfaction Score")
plt.xlabel("Satisfaction Score")
plt.ylabel("Churn Rate (%)")

for bar, rate in zip(bars, satisfaction_summary["churn_rate_percent"]):
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height(),
        f"{rate:.1f}%",
        ha="center",
        va="bottom",
    )

plt.tight_layout()
plt.savefig("churn_by_satisfaction.png")
plt.show()



# compresion of churned and retained customers
comparison = (
    df.groupby("churn")
    .agg(
        customers=("customer_id", "count"),
        avg_tenure_months=("tenure_months", "mean"),
        avg_monthly_charges=("monthly_charges", "mean"),
        avg_satisfaction=("satisfaction_score", "mean"),
        avg_support_tickets=("support_tickets_90d", "mean"),
        avg_usage_change_pct=("usage_change_pct", "mean"),
    )
    .reset_index()
)

comparison["customer_status"] = comparison["churn"].map({
    0: "Retained",
    1: "Churned",
})

comparison = comparison[
    [
        "customer_status",
        "customers",
        "avg_tenure_months",
        "avg_monthly_charges",
        "avg_satisfaction",
        "avg_support_tickets",
        "avg_usage_change_pct",
    ]
].round(2)

print("\nChurned vs retained comparison:")
print(comparison)

comparison.to_csv("churned_vs_retained_summary.csv", index=False)



# satisfaction chart of churned vs retained customers
plt.figure(figsize=(7, 5))

bars = plt.bar(
    comparison["customer_status"],
    comparison["avg_satisfaction"],
    color=["steelblue", "orange"],
)

plt.title("Average Satisfaction: Churned vs Retained")
plt.xlabel("Customer Status")
plt.ylabel("Average Satisfaction Score")
plt.ylim(0, 5)

for bar, score in zip(bars, comparison["avg_satisfaction"]):
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height(),
        f"{score:.2f}",
        ha="center",
        va="bottom",
    )

plt.tight_layout()
plt.savefig("satisfaction_by_status.png")
plt.show()