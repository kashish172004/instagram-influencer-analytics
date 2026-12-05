
import pandas as pd

# Load campaign tracking data
df = pd.read_csv("data/phase4/campaign_tracking.csv")

# Calculate conversion rate
df["conversion_rate"] = (
    df["conversions"] / df["clicks"] * 100
)

# Calculate ROI
df["roi"] = (
    (df["revenue"] - df["campaign_cost"])
    / df["campaign_cost"] * 100
)

# Display results
print("\n===== CAMPAIGN PERFORMANCE =====")
print(df)

# Identify best ROI campaign
best_campaign = df.loc[df["roi"].idxmax()]

print("\n===== BEST PERFORMING INFLUENCER =====")
print("Influencer:", best_campaign["influencer"])
print("ROI:", round(best_campaign["roi"], 2), "%")
print("Conversion Rate:", round(best_campaign["conversion_rate"], 2), "%")
print("\n===== OVERALL CAMPAIGN SUMMARY =====")

total_cost = df["campaign_cost"].sum()
total_revenue = df["revenue"].sum()
total_conversions = df["conversions"].sum()
total_clicks = df["clicks"].sum()

overall_roi = (
    (total_revenue - total_cost) / total_cost
) * 100

overall_conversion_rate = (
    total_conversions / total_clicks
) * 100

print("Total Campaign Cost: ₹", total_cost)
print("Total Revenue: ₹", total_revenue)
print("Total Conversions:", total_conversions)
print("Overall ROI:", round(overall_roi, 2), "%")
print("Overall Conversion Rate:", round(overall_conversion_rate, 2), "%")
