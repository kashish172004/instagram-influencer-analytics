
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================


st.set_page_config(
    page_title="SR NEXT | Influencer Analytics",
    page_icon="📊",
    layout="wide"
)

st.title("📊 SR NEXT")

st.markdown(
    """
    ### AI-Powered Instagram Influencer Analytics

    Analyze influencer performance, compare engagement,
    and discover suitable creators for brand campaigns.
    """
)


# ==========================================
# 2. LOAD DATA
# ==========================================

PROJECT_DIR = Path(__file__).resolve().parent

DATA_FILE = (
    PROJECT_DIR
    / "data"
    / "processed"
    / "influencers_features.csv"
)


# ==========================================
# LOAD AND VALIDATE DATA
# ==========================================

REQUIRED_COLUMNS = [
    "username",
    "name",
    "followers",
    "country",
    "category",
    "rank",
    "follower_category"
]

if not DATA_FILE.exists():
    st.error("Dataset not found. Please check the data/processed folder.")
    st.stop()

@st.cache_data
def load_data():
    return pd.read_csv(DATA_FILE)

try:
    df = load_data()

    missing_columns = [
        column for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        st.error(f"Missing required columns: {missing_columns}")
        st.stop()

    if df.empty:
        st.error("The dataset is empty. Please check your CSV file.")
        st.stop()

except Exception as error:
    st.error(f"Unable to load dataset: {error}")
    st.stop()


# ==========================================
# 3. DASHBOARD HEADER
# ==========================================

st.title("📊 SR NEXT")
st.header("Instagram Influencer Analytics")

st.markdown(
    """
    An interactive dashboard to explore Instagram influencer
    accounts, follower segments, content categories,
    and country-wise distribution.
    """
)

st.divider()

# ==========================================
# 4. SIDEBAR FILTERS
# ==========================================

st.sidebar.title("Dashboard Filters")

countries = sorted(
    df["country"].dropna().unique().tolist()
)

categories = sorted(
    df["category"].dropna().unique().tolist()
)

segments = sorted(
    df["follower_category"].dropna().unique().tolist()
)

selected_countries = st.sidebar.multiselect(
    "Select Country",
    countries
)

selected_categories = st.sidebar.multiselect(
    "Select Category",
    categories
)

selected_segments = st.sidebar.multiselect(
    "Select Follower Segment",
    segments
)

# Apply filters

filtered_df = df.copy()

if selected_countries:
    filtered_df = filtered_df[
        filtered_df["country"].isin(selected_countries)
    ]

if selected_categories:
    filtered_df = filtered_df[
        filtered_df["category"].isin(selected_categories)
    ]

if selected_segments:
    filtered_df = filtered_df[
        filtered_df["follower_category"].isin(selected_segments)
    ]

# ==========================================
# INFLUENCER USERNAME SEARCH
# ==========================================

st.sidebar.divider()
st.sidebar.subheader("Search Influencer")

search_username = st.sidebar.text_input(
    "Enter Instagram username",
    placeholder="e.g. cristiano"
)

if search_username:
    filtered_df = filtered_df[
        filtered_df["username"].astype(str).str.contains(
            search_username,
            case=False,
            na=False
        )
    ]
# ==========================================
# 5. KEY PERFORMANCE INDICATORS
# ==========================================

st.subheader("Dashboard Overview")

col1, col2, col3, col4 = st.columns(4)

total_influencers = len(filtered_df)

average_followers = (
    filtered_df["followers"].mean()
    if not filtered_df.empty else 0
)

total_countries = filtered_df["country"].nunique()

total_categories = filtered_df["category"].nunique()

col1.metric(
    "Total Influencers",
    f"{total_influencers:,}"
)

col2.metric(
    "Average Followers",
    f"{average_followers:,.0f}"
)

col3.metric(
    "Countries",
    f"{total_countries:,}"
)

col4.metric(
    "Categories",
    f"{total_categories:,}"
)

st.divider()

# ==========================================
# 6. FOLLOWER SEGMENT ANALYSIS
# ==========================================

st.subheader("👥 Follower Segment Distribution")

segment_counts = filtered_df[
    "follower_category"
].value_counts()

if not segment_counts.empty:

    fig1, ax1 = plt.subplots(figsize=(9, 4))

    segment_counts.plot(
        kind="bar",
        ax=ax1
    )

    ax1.set_xlabel("Follower Segment")
    ax1.set_ylabel("Number of Influencers")
    ax1.set_title("Influencers by Follower Segment")

    plt.xticks(rotation=0)
    plt.tight_layout()

    st.pyplot(fig1)
    plt.close(fig1)

else:
    st.info("No data available for the selected filters.")

st.divider()

# ==========================================
# 7. CONTENT CATEGORY ANALYSIS
# ==========================================

st.subheader("📂 Content Category Analysis")

category_counts = (
    filtered_df["category"]
    .fillna("Unknown")
    .value_counts()
)

if not category_counts.empty:

    fig2, ax2 = plt.subplots(figsize=(10, 5))

    category_counts.plot(
        kind="bar",
        ax=ax2
    )

    ax2.set_xlabel("Content Category")
    ax2.set_ylabel("Number of Influencers")
    ax2.set_title("Influencers by Content Category")

    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    st.pyplot(fig2)
    plt.close(fig2)

else:
    st.info("No category data available.")

st.divider()

# ==========================================
# 8. COUNTRY-WISE ANALYSIS
# ==========================================

st.subheader("🌍 Top 10 Countries")

country_counts = (
    filtered_df["country"]
    .fillna("Unknown")
    .value_counts()
    .head(10)
)

if not country_counts.empty:

    fig3, ax3 = plt.subplots(figsize=(10, 5))

    country_counts.plot(
        kind="bar",
        ax=ax3
    )

    ax3.set_xlabel("Country")
    ax3.set_ylabel("Number of Influencers")
    ax3.set_title("Top 10 Countries by Influencer Count")

    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    st.pyplot(fig3)
    plt.close(fig3)

else:
    st.info("No country data available.")

st.divider()

# ==========================================
# 9. INFLUENCER DATA TABLE
# ==========================================

st.subheader("📋 Influencer Records")

st.write(
    f"Showing {len(filtered_df):,} influencer records."
)

st.dataframe(
    filtered_df,
    width="stretch",
    hide_index=True
)

# ==========================================
# INDIVIDUAL INFLUENCER PROFILE
# ==========================================

st.divider()
st.subheader("🔎 Influencer Profile")

if not filtered_df.empty:

    selected_username = st.selectbox(
        "Choose an influencer",
        filtered_df["username"].dropna().unique()
    )

    profile = filtered_df[
        filtered_df["username"] == selected_username
    ].iloc[0]

    st.markdown(f"### @{profile['username']}")

    p1, p2, p3 = st.columns(3)

    p1.metric(
        "Followers",
        f"{profile['followers']:,.0f}"
    )

    p2.metric(
        "Account Rank",
        f"{profile['rank']:,}"
    )

    p3.metric(
        "Follower Segment",
        str(profile["follower_category"])
    )

    st.write("**Full Name:**", profile["name"])
    st.write("**Country:**", profile["country"])
    st.write("**Category:**", profile["category"])

else:
    st.info("No influencer profiles match your filters.")

# ==========================================
# 10. DOWNLOAD FILTERED DATA
# ==========================================

st.subheader("⬇️ Download Data")

csv_data = filtered_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="Download Filtered Data as CSV",
    data=csv_data,
    file_name="filtered_influencers.csv",
    mime="text/csv"
)
# ==========================================
# 11. BRAND CAMPAIGN RECOMMENDATION
# ==========================================

st.divider()

st.header("🎯 Brand Campaign Recommendation")

# Load Phase 2 post-level data
posts_df = pd.read_csv("data/phase2/posts.csv")

# Calculate engagement rate
posts_df["engagement_rate"] = (
    (posts_df["likes"] + posts_df["comments"])
    / posts_df["followers"]
) * 100

# Calculate average engagement per influencer
campaign_data = posts_df.groupby(
    ["username", "category", "followers"],
    as_index=False
)["engagement_rate"].mean()

# Campaign inputs
min_engagement = st.number_input(
    "Minimum Engagement Rate (%)",
    min_value=0.0,
    value=5.0
)

max_followers = st.number_input(
    "Maximum Followers",
    min_value=1,
    value=60000
)

preferred_category = st.selectbox(
    "Preferred Category",
    ["Beauty", "Fashion"]
)

# Filter influencers
campaign_shortlist = campaign_data[
    (campaign_data["engagement_rate"] >= min_engagement)
    & (campaign_data["followers"] < max_followers)
    & (campaign_data["category"] == preferred_category)
]
# Campaign Performance Summary

st.subheader("📊 Campaign Summary")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Eligible Influencers",
    len(campaign_shortlist)
)

if not campaign_shortlist.empty:

    col2.metric(
        "Average Engagement",
        f"{campaign_shortlist['engagement_rate'].mean():.2f}%"
    )

    col3.metric(
        "Highest Engagement",
        f"{campaign_shortlist['engagement_rate'].max():.2f}%"
    )

else:
    col2.metric("Average Engagement", "N/A")
    col3.metric("Highest Engagement", "N/A")
st.subheader("Eligible Influencers")


if not campaign_shortlist.empty:

    campaign_shortlist = campaign_shortlist.sort_values(
        by="engagement_rate",
        ascending=False
    )

    st.dataframe(campaign_shortlist)

    st.subheader("📈 Influencer Engagement Comparison")

    st.bar_chart(
        campaign_shortlist.set_index("username")["engagement_rate"]
    )

    best_match = campaign_shortlist.iloc[0]

    st.success(
        f"Best Recommendation: {best_match['username']}"
    )

    st.write(
        f"Engagement Rate: {best_match['engagement_rate']:.2f}%"
    )

    st.write(
        "Reason: Highest engagement among eligible influencers."
    )

    campaign_csv = campaign_shortlist.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        "Download Campaign Report",
        data=campaign_csv,
        file_name="brand_campaign_report.csv",
        mime="text/csv"
    )

else:
    st.warning("No influencers match these campaign requirements.")

# ==========================================
# 11. FOOTER
# ==========================================

st.divider()

st.caption(
    "SR NEXT | Instagram Influencer Analytics | "
    "Built using Python, Pandas, Matplotlib and Streamlit"
)
# ==========================================
# 12. ENGAGEMENT RATE PREDICTION
# ==========================================

import joblib

st.divider()

st.header("🤖 ML-Based Engagement Rate Prediction")

# Load trained model
model = joblib.load("data/phase2/engagement_model.pkl")

st.write("Enter post details to estimate engagement rate.")

likes = st.number_input("Expected Likes", min_value=0, value=2000)

comments = st.number_input("Expected Comments", min_value=0, value=150)

followers = st.number_input("Followers", min_value=1, value=50000)

if st.button("Predict Engagement Rate"):

    prediction = model.predict(
        [[likes, comments, followers]]
    )

    st.success(
        f"Predicted Engagement Rate: {prediction[0]:.2f}%"
    )
