import pandas as pd

# Load the CSV dataset
file_path = "data/phase2/posts.csv"

df = pd.read_csv(file_path)
print("\nMissing Values:")
print(df.isnull().sum())
print("\n===== DATA QUALITY REPORT =====")
print("Missing Values:", df.isnull().sum().sum())
print("Duplicate Rows:", df.duplicated().sum())
print("Negative Followers:", (df["followers"] < 0).sum())
print("Negative Likes:", (df["likes"] < 0).sum())
print("Negative Comments:", (df["comments"] < 0).sum())
print("Zero Followers:", (df["followers"] == 0).sum())

if (
    df.isnull().sum().sum() == 0
    and df.duplicated().sum() == 0
    and (df["followers"] >= 0).all()
    and (df["likes"] >= 0).all()
    and (df["comments"] >= 0).all()
    and (df["followers"] > 0).all()
):
    print("\nDATASET IS CLEAN")
else:
    print("\nDATASET HAS ISSUES")
if (df["followers"] == 0).any():
    print("\nWARNING: Some posts have zero followers!")
else:
    print("\nAll posts have valid follower counts.")

print("Duplicate Post IDs:", df["post_id"].duplicated().sum())
print("\n===== DATASET SUMMARY =====")
print("Total Posts:", len(df))
print("Total Influencers:", df["username"].nunique())
print("Total Likes:", df["likes"].sum())
print("Total Comments:", df["comments"].sum())
# Display first five records
print(df.head())

print("\nInfluencer Categories:")
print(df["category"])
# Explore dataset
print("\nDataset Shape:")
print(df.shape)

print("\nDataset Information:")
df.info()


print("\nStatistical Summary:")
print(df.describe())

print(df["likes"].sum())


print(df["comments"].sum())
print("\nAverage Likes Per Influencer:")

average_likes = df.groupby("username")["likes"].mean()

print(average_likes)
print("\nNumber of Posts Per Influencer:")

post_count = df.groupby("username")["post_id"].count()

print(post_count)
print("\nTop Influencer by Average Likes:")

average_likes = df.groupby("username")["likes"].mean()

top_influencer = average_likes.idxmax()

print("Top Influencer:", top_influencer)
print("Average Likes:", average_likes.max())
# Calculate engagement rate for each post
df["engagement_rate"] = (
    (df["likes"] + df["comments"]) / df["followers"]
) * 100

overall_engagement = df["engagement_rate"].mean()

print("\nOverall Average Engagement Rate:")
print(round(overall_engagement, 2), "%")
overall_engagement = df["engagement_rate"].mean()

print("\nOverall Average Engagement Rate:")
print(round(overall_engagement, 2), "%")
print("\nEngagement Rate Per Post:")
print(df[["username", "post_id", "engagement_rate"]])  
print("\nAverage Engagement Rate Per Influencer:")

average_engagement = df.groupby("username")["engagement_rate"].mean()
industry_average = average_engagement.mean()
for username, engagement in average_engagement.items():

    if engagement > industry_average:
        status = "Above Benchmark"

    elif engagement < industry_average:
        status = "Below Benchmark"

    else:
        status = "At Benchmark"

    print(username, "-", status)

print("\n===== CAMPAIGN INTELLIGENCE =====")
print("Average Influencer Engagement:", round(industry_average, 2), "%")

print(average_engagement)
print("\nTop Influencer by Engagement Rate:")

top_engagement_influencer = average_engagement.idxmax()
print("Top Influencer:", top_engagement_influencer)
print("Engagement Rate:", average_engagement.max())

print("\nInfluencer Ranking:")

influencer_ranking = average_engagement.sort_values(ascending=False)
# AI-style automated insights

top_influencer = average_engagement.idxmax()
top_engagement = average_engagement.max()

lowest_influencer = average_engagement.idxmin()
lowest_engagement = average_engagement.min()

print("\n===== AUTOMATED INFLUENCER INSIGHTS =====")

print(
    f"{top_influencer} has the highest engagement "
    f"rate of {top_engagement:.2f}%."
)

print(
    f"{lowest_influencer} has the lowest engagement "
    f"rate of {lowest_engagement:.2f}%."
)

print(influencer_ranking)  
ranking_table = influencer_ranking.reset_index()

ranking_table["rank"] = range(1, len(ranking_table) + 1)

print("\nFinal Influencer Ranking Table:")
print(ranking_table)
ranking_table.to_csv("data/phase2/influencer_ranking.csv", index=False)
# Get unique influencer follower information
influencer_followers = df[
    ["username", "followers", "category"]
].drop_duplicates()

print("\nUnique Influencer Followers:")
print(influencer_followers)
# Combine ranking and follower information
recommendation_data = ranking_table.merge(
    influencer_followers,
    on="username"
)

print("\nCombined Influencer Data:")
print("\nCombined Influencer Data:")
print(recommendation_data)

# Get campaign requirements
min_engagement = float(input("Enter minimum engagement rate: "))
max_followers = int(input("Enter maximum follower count: "))

preferred_category = input(
    "Do you want Beauty or Fashion? "
).strip().title()

# Recommend influencers
recommended_influencers = recommendation_data[
    (recommendation_data["engagement_rate"] >= min_engagement) &
    (recommendation_data["followers"] < max_followers) &
    (recommendation_data["category"] == preferred_category)
]

print("\nRecommended Influencers:")
print(recommended_influencers)
# Calculate campaign suitability score
recommendation_data["suitability_score"] = (
    recommendation_data["engagement_rate"] * 0.7
)
print("\nCampaign Suitability Scores:")
print(recommendation_data[["username", "engagement_rate", "suitability_score"]])
suitability_ranking = recommendation_data.sort_values(
    by="suitability_score",
    ascending=False
)

print("\nFinal Suitability Ranking:")
print(suitability_ranking)
suitability_ranking.to_csv(
    "data/phase2/suitability_ranking.csv",
    index=False
)
# Calculate audience fit score
max_audience = recommendation_data["followers"].max()

recommendation_data["audience_fit"] = (
    recommendation_data["followers"] / max_audience
) * 10

print("\nAudience Fit Scores:")
print(recommendation_data[["username", "followers", "audience_fit"]])
# Calculate combined campaign score
recommendation_data["final_score"] = (
    (recommendation_data["suitability_score"] * 0.7) +
    (recommendation_data["audience_fit"] * 0.3)
)

print("\nFinal Campaign Scores:")
print(recommendation_data[
    ["username", "suitability_score", "audience_fit", "final_score"]
])
# Rank influencers by final campaign score
final_ranking = recommendation_data.sort_values(
    by="final_score",
    ascending=False
)

print("\nFinal Campaign Ranking:")
print(final_ranking)
final_ranking.to_csv(
    "data/phase2/final_campaign_ranking.csv",
    index=False
)

print("\nFinal campaign ranking saved successfully!")
print("\nSuitability ranking saved successfully!")

# Filter influencers eligible for the campaign

campaign_shortlist = recommendation_data[
    (recommendation_data["engagement_rate"] >= min_engagement) &
    (recommendation_data["followers"] < max_followers) &
    (recommendation_data["category"] == preferred_category)
]

# Rank eligible influencers by final score

campaign_shortlist = campaign_shortlist.sort_values(
    by="final_score",
    ascending=False
)
print("\n===== BRAND RECOMMENDATION =====")

if not campaign_shortlist.empty:

    best_match = campaign_shortlist.iloc[0]

    print(
        f"Recommended Influencer: {best_match['username']}"
    )

    print(
        f"Engagement Rate: {best_match['engagement_rate']:.2f}%"
    )

    print(
        f"Reason: Matches the campaign requirements "
        f"and has the highest final score."
    )

else:
    print("No influencer matches all campaign requirements.")
# Explain why each influencer was recommended

print("\n===== INDIVIDUAL RECOMMENDATION REASONS =====")

if not campaign_shortlist.empty:

    best_engagement = campaign_shortlist.iloc[0]["engagement_rate"]

    for _, influencer in campaign_shortlist.iterrows():

        if influencer["engagement_rate"] == best_engagement:
            reason = "Highest engagement rate among eligible influencers."

        else:
            reason = (
                f"Eligible, but engagement is "
                f"{best_engagement - influencer['engagement_rate']:.2f}% "
                f"lower than the top influencer."
            )

        print(f"{influencer['username']}: {reason}")

else:
    print("No eligible influencers to explain.")
print("\nBrand Campaign Shortlist:")
print(campaign_shortlist)
# Add recommendation reasons to campaign shortlist

if not campaign_shortlist.empty:

    best_engagement = campaign_shortlist.iloc[0]["engagement_rate"]

    campaign_shortlist["recommendation_reason"] = campaign_shortlist[
        "engagement_rate"
    ].apply(
        lambda engagement:
        "Highest engagement among eligible influencers."
        if engagement == best_engagement
        else f"Engagement is {best_engagement - engagement:.2f}% lower than the top influencer."
    )
# Save brand campaign recommendations

campaign_shortlist.to_csv(
    "data/phase2/brand_campaign_shortlist.csv",
    index=False
)

print("\nBrand campaign shortlist saved successfully!")

# Brand Campaign Report

total_recommended = len(campaign_shortlist)

print("\n===== BRAND CAMPAIGN REPORT =====")
print("Total Eligible Influencers:", total_recommended)

# Find the best recommended influencer

if not campaign_shortlist.empty:

    best_influencer = campaign_shortlist.iloc[0]

    print("\nBest Recommended Influencer:")
    print("Username:", best_influencer["username"])
    print("Final Score:", best_influencer["final_score"])

else:
    print("\nNo eligible influencers found.")
# Calculate average engagement rate

if not campaign_shortlist.empty:

    average_er = campaign_shortlist["engagement_rate"].mean()

    print("\nAverage Campaign Engagement Rate:")
    print(round(average_er, 2), "%")
# Display final campaign ranking

print("\nComplete Brand Campaign Ranking:")

print(campaign_shortlist[
    ["username", "category", "followers",
     "engagement_rate", "final_score"]
].to_string(index=False))

# Export complete brand campaign report

campaign_shortlist[
    ["username", "category", "followers",
     "engagement_rate", "final_score"]
].to_csv(
    "data/phase2/complete_brand_campaign_report.csv",
    index=False
)

print("\nComplete brand campaign report exported successfully!")
# Display brand campaign requirements

print("\nCampaign Requirements:")
print("Minimum Engagement Rate:", min_engagement, "%")
print("Maximum Followers:", max_followers)
print("Preferred Category:", preferred_category)
# Add campaign requirements to report

campaign_shortlist["minimum_engagement_required"] = min_engagement
campaign_shortlist["maximum_followers_allowed"] = max_followers
campaign_shortlist["preferred_category"] = preferred_category

# Export updated report

campaign_shortlist.to_csv(
    "data/phase2/complete_brand_campaign_report.csv",
    index=False
)

print("\nUpdated campaign report saved successfully!")
