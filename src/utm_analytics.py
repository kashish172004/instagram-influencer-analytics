
import pandas as pd

# Load UTM tracking data
df = pd.read_csv("data/phase4/utm_visits.csv")

# Calculate conversion rate
df["conversion_rate"] = (
    df["conversions"] / df["clicks"] * 100
)

print("\n===== UTM CAMPAIGN ANALYTICS =====")
print(df.to_string(index=False))

# Total metrics
total_clicks = df["clicks"].sum()
total_conversions = df["conversions"].sum()

overall_rate = (
    total_conversions / total_clicks * 100
)

print("\n===== OVERALL PERFORMANCE =====")
print("Total Clicks:", total_clicks)
print("Total Conversions:", total_conversions)
print("Overall Conversion Rate:", round(overall_rate, 2), "%")

# Best converting influencer
best = df.loc[df["conversion_rate"].idxmax()]

print("\n===== BEST CONVERSION RATE =====")
print("Influencer:", best["influencer"])
print("Conversion Rate:", round(best["conversion_rate"], 2), "%")
