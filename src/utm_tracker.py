
import pandas as pd
from urllib.parse import urlencode

# Campaign details
website_url = "https://example.com/products"

campaign = "beauty_launch"
source = "instagram"
medium = "influencer"

influencers = ["creator_a", "creator_b", "creator_c"]

print("\n===== INFLUENCER UTM TRACKING LINKS =====")

for influencer in influencers:

    parameters = {
        "utm_source": source,
        "utm_medium": medium,
        "utm_campaign": campaign,
        "utm_content": influencer
    }

    tracking_url = website_url + "?" + urlencode(parameters)

    print(f"\n{influencer}:")
    print(tracking_url)
