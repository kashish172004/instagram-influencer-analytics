
import streamlit as st
import pandas as pd
import ollama

st.set_page_config(
    page_title="SR NEXT Master Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("🚀 SR NEXT Master Analytics Dashboard")
st.caption("Campaign ROI | UTM Tracking | Affiliate Analytics")


# Load datasets with error handling
try:
    campaign = pd.read_csv("data/phase4/campaign_tracking.csv")
    utm = pd.read_csv("data/phase4/utm_visits.csv")
    affiliate = pd.read_csv("data/phase4/affiliate_sales.csv")

except FileNotFoundError as e:
    st.error(f"Dataset file not found: {e}")
    st.stop()

except pd.errors.EmptyDataError:
    st.error("One of the CSV files is empty.")
    st.stop()

except Exception as e:
    st.error(f"Error loading datasets: {e}")
    st.stop()
# Validate required columns
required_columns = {
    "campaign": [
        "influencer", "campaign", "campaign_cost",
        "clicks", "conversions", "revenue"
    ],
    "utm": [
        "influencer", "campaign", "clicks", "conversions"
    ],
    "affiliate": [
        "influencer", "product", "units_sold",
        "price_per_unit", "commission_rate"
    ]
}

datasets = {
    "Campaign": (campaign, required_columns["campaign"]),
    "UTM": (utm, required_columns["utm"]),
    "Affiliate": (affiliate, required_columns["affiliate"])
}

for name, (df, columns) in datasets.items():
    missing = [col for col in columns if col not in df.columns]

    if missing:
        st.error(f"{name} dataset is missing columns: {missing}")
        st.stop()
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

# Affiliate calculations
affiliate["Sales Revenue"] = (
    affiliate["units_sold"] * affiliate["price_per_unit"]
)

affiliate["Commission"] = (
    affiliate["Sales Revenue"] * affiliate["commission_rate"] / 100
)

# Overall KPIs
total_cost = campaign["campaign_cost"].sum()
total_revenue = campaign["revenue"].sum()
overall_roi = (total_revenue - total_cost) / total_cost * 100

total_clicks = utm["clicks"].sum()
total_conversions = utm["conversions"].sum()
conversion_rate = total_conversions / total_clicks * 100

affiliate_revenue = affiliate["Sales Revenue"].sum()
total_commission = affiliate["Commission"].sum()
# Influencer Filter
st.sidebar.header("Influencer Filters")

influencers = sorted(campaign["influencer"].unique())

selected_influencer = st.sidebar.selectbox(
    "Select Influencer",
    ["All Influencers"] + influencers
)

if selected_influencer != "All Influencers":
    campaign = campaign[
        campaign["influencer"] == selected_influencer
    ]

    utm = utm[
        utm["influencer"] == selected_influencer
    ]

    affiliate = affiliate[
        affiliate["influencer"] == selected_influencer
    ]

# KPI cards
c1, c2, c3, c4 = st.columns(4)

c1.metric("Campaign Cost", f"₹{total_cost:,.0f}")
c2.metric("Campaign Revenue", f"₹{total_revenue:,.0f}")
c3.metric("Campaign ROI", f"{overall_roi:.2f}%")
c4.metric("UTM Conversion", f"{conversion_rate:.2f}%")

st.divider()

# Campaign analytics
st.header("1. Campaign ROI Analytics")
st.dataframe(campaign, width="stretch")
# Download UTM report
utm_csv = utm.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download UTM Report",
    data=utm_csv,
    file_name="sr_next_utm_report.csv",
    mime="text/csv"
)
# Download campaign report
campaign_csv = campaign.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Campaign Report",
    data=campaign_csv,
    file_name="sr_next_campaign_report.csv",
    mime="text/csv"
)
st.bar_chart(campaign.set_index("influencer")["ROI"])

# UTM analytics
st.header("2. UTM Tracking Analytics")
st.dataframe(utm, width="stretch")
st.bar_chart(utm.set_index("influencer")["clicks"])
st.bar_chart(utm.set_index("influencer")["conversions"])

# Affiliate analytics
st.header("3. Affiliate Revenue Analytics")

a1, a2, a3 = st.columns(3)
a1.metric("Products Sold", int(affiliate["units_sold"].sum()))
a2.metric("Affiliate Revenue", f"₹{affiliate_revenue:,.0f}")
a3.metric("Influencer Commission", f"₹{total_commission:,.0f}")

st.dataframe(affiliate, width="stretch")
# Download affiliate report
affiliate_csv = affiliate.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Affiliate Report",
    data=affiliate_csv,
    file_name="sr_next_affiliate_report.csv",
    mime="text/csv"
)

st.subheader("Affiliate Revenue by Influencer")
st.bar_chart(
    affiliate.set_index("influencer")["Sales Revenue"]
)

st.subheader("Commission by Influencer")
st.bar_chart(
    affiliate.set_index("influencer")["Commission"]
)

# Best performers
best_roi = campaign.loc[campaign["ROI"].idxmax()]
best_commission = affiliate.loc[affiliate["Commission"].idxmax()]

st.header("4. Performance Insights")

st.success(
    f"Highest ROI: {best_roi['influencer']} "
    f"({best_roi['ROI']:.2f}%)"
)

st.info(
    f"Highest Affiliate Commission: {best_commission['influencer']} "
    f"(₹{best_commission['Commission']:.0f})"
)
# Automated Campaign Recommendations
st.header("5. Automated Campaign Recommendations")

st.caption("Rule-based recommendations based on campaign ROI and conversion rate.")

for _, row in campaign.iterrows():

    influencer = row["influencer"]
    roi = row["ROI"]
    conversion_rate = row["Conversion Rate"]

    if roi >= 100 and conversion_rate >= 5:
        recommendation = "Strong performance. Consider increasing the campaign budget."

    elif roi >= 0:
        recommendation = "Campaign is profitable. Test new content and improve conversions."

    else:
        recommendation = "Campaign is losing money. Review costs and campaign strategy."

    st.write(f"**{influencer}:** {recommendation}")
st.caption(
    "SR NEXT | Demonstration project using synthetic campaign data."
)

# Local AI Marketing Assistant
st.divider()
st.header("6. 🤖 SR NEXT AI Marketing Assistant")
st.caption("Powered by Ollama and Llama 3.2 — runs locally")

with st.form("ai_assistant_form"):
    user_question = st.text_input(
        "Ask an Instagram marketing question:",
        placeholder="How can I improve influencer engagement?"
    )

    ask_button = st.form_submit_button("Generate AI Advice")

if ask_button:
    if user_question.strip():
        with st.spinner("AI is generating your answer..."):
            try:
                response = ollama.chat(
                    model="llama3.2",
                    messages=[
                        {
                            "role": "system",
                            "content": "You are an expert Instagram influencer marketing assistant. Give practical, clear advice."
                        },
                        {
                            "role": "user",
                            "content": user_question
                        }
                    ]
                )

                st.success("AI Response")
                st.write(response["message"]["content"])

            except Exception as e:
                st.error(f"AI Assistant Error: {e}")
                st.info("Check that Ollama is running and llama3.2 is installed.")
    else:
        st.warning("Please enter a question.")
