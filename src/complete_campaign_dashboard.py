
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="SR NEXT Complete Campaign Analytics",
    page_icon="📊",
    layout="wide"
)

st.title("SR NEXT – Complete Campaign Analytics")
st.caption("Influencer Tracking, UTM Analytics & ROI")

# Load datasets
campaign = pd.read_csv("data/phase4/campaign_tracking.csv")
utm = pd.read_csv("data/phase4/utm_visits.csv")

# Campaign calculations
campaign["ROI"] = (
    (campaign["revenue"] - campaign["campaign_cost"])
    / campaign["campaign_cost"] * 100
)

campaign["Conversion Rate"] = (
    campaign["conversions"] / campaign["clicks"] * 100
)

# UTM calculations
utm["Conversion Rate"] = (
    utm["conversions"] / utm["clicks"] * 100
)

# Overall KPIs
total_cost = campaign["campaign_cost"].sum()
total_revenue = campaign["revenue"].sum()
overall_roi = (total_revenue - total_cost) / total_cost * 100

total_clicks = utm["clicks"].sum()
total_conversions = utm["conversions"].sum()
conversion_rate = total_conversions / total_clicks * 100

# KPI cards
c1, c2, c3, c4 = st.columns(4)

c1.metric("Campaign Cost", f"₹{total_cost:,.0f}")
c2.metric("Revenue", f"₹{total_revenue:,.0f}")
c3.metric("ROI", f"{overall_roi:.2f}%")
c4.metric("Conversion Rate", f"{conversion_rate:.2f}%")

st.divider()

# Campaign performance
st.header("1. Influencer Campaign Performance")
st.dataframe(campaign, width="stretch")

st.subheader("ROI by Influencer")
st.bar_chart(campaign.set_index("influencer")["ROI"])

# UTM analytics
st.header("2. UTM Tracking Analytics")
st.dataframe(utm, width="stretch")

st.subheader("Clicks by Influencer")
st.bar_chart(utm.set_index("influencer")["clicks"])

st.subheader("Conversions by Influencer")
st.bar_chart(utm.set_index("influencer")["conversions"])

# Best performer
best = campaign.loc[campaign["ROI"].idxmax()]

st.success(
    f"Highest ROI influencer: {best['influencer']} "
    f"({best['ROI']:.2f}%)"
)

st.caption(
    "Demo analytics using synthetic campaign and UTM data."
)
