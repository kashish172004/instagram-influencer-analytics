
# 📊 Instagram Influencer Analytics

**SR NEXT – Data Analytics Project**

An end-to-end Python data analytics project that explores Instagram influencer account data, performs data cleaning, creates useful features, and visualizes influencer distribution across countries and categories.

## 🎯 Project Overview

The project analyzes Instagram account-level data to understand how influencers are distributed across different follower ranges, countries, and content categories.

The goal is to transform raw data into structured datasets and visual insights that can support influencer research and discovery.

## 🛠️ Technologies Used

- Python
- Pandas
- Matplotlib
- CSV Data Processing
- Git & GitHub
- Visual Studio Code

## 📁 Project Structure

```text
instagram-influencer-analytics/
│
├── data/
│   ├── raw/
│   │   ├── instagram_latest.csv
│   │   └── influencers.csv
│   │
│   └── processed/
│       ├── category_distribution.png
│       ├── top_countries.png
│       ├── country_category_analysis.csv
│       ├── influencer_analysis.csv
│       ├── influencers_cleaned.csv
│       ├── influencers_features.csv
│       └── influencers_under_1m.csv
│
├── src/
│   ├── analyze_data.py
│   ├── category_visualization.py
│   ├── country_category_analysis.py
│   ├── create_sample_data.py
│   ├── data_quality_check.py
│   ├── feature_engineering.py
│   ├── filter_influencers.py
│   └── influencer_visualization.py
│
├── .gitignore
└── README.md
```

## ⚙️ Project Workflow

1. Load raw Instagram influencer account data.
2. Clean and filter records.
3. Remove duplicate usernames.
4. Filter accounts with fewer than 1 million followers.
5. Create follower-based influencer segments.
6. Analyze country and category distributions.
7. Generate charts and processed CSV datasets.
8. Perform data quality checks.

## 📈 Key Analysis Results

The analysis produced **7,241 influencer records** after filtering and cleaning.

### Influencer Segmentation

| Influencer Segment | Follower Range |
|---|---:|
| Nano | Below 10K |
| Micro | 10K–49,999 |
| Mid-tier | 50K–499,999 |
| Macro | 500K–999,999 |

### Top Countries by Influencer Count

| Country | Influencer Count |
|---|---:|
| United States | 1,957 |
| United Kingdom | 615 |
| Japan | 402 |
| France | 361 |
| Germany | 313 |

### Data Quality

- Total records analyzed: 7,241
- Duplicate usernames after cleaning: 0
- Duplicate rows: 0
- Invalid follower records: 0
- Missing country values: 262

## 📊 Visualizations

### Influencer Distribution by Category

![Category Distribution](data/processed/category_distribution.png)

### Top Countries by Influencer Count

![Top Countries](data/processed/top_countries.png)

## 📂 Processed Datasets

- `influencers_under_1m.csv` – filtered influencer accounts.
- `influencers_features.csv` – dataset containing engineered follower-based features and segments.
- `country_category_analysis.csv` – country and category analysis.
- `influencers_cleaned.csv` – small sample dataset.
- `influencer_analysis.csv` – small sample analysis dataset.

**Note:** The last two files are sample/demo outputs, not the full real-world dataset analysis.

## ▶️ How to Run the Project

Clone the repository:

```bash
git clone https://github.com/kashish172004/instagram-influencer-analytics.git
cd instagram-influencer-analytics
```

Install dependencies:

```bash
pip install pandas matplotlib
```

Run the analysis scripts in this order:

```bash
python src/filter_influencers.py
python src/feature_engineering.py
python src/influencer_visualization.py
python src/category_visualization.py
python src/country_category_analysis.py
python src/data_quality_check.py
```

## ⚠️ Project Limitations

- The dataset contains account-level information, not individual post-level likes and comments.
- Actual engagement rates cannot be calculated from the available fields.
- The project currently focuses on data cleaning, feature engineering, descriptive analysis, and visualization.
- It does not yet implement machine learning predictions or automated influencer recommendations.

## 🚀 Future Improvements

- Build an interactive analytics dashboard.
- Add machine learning-based influencer classification.
- Explore engagement analysis when post-level data becomes available.
- Develop an influencer discovery and recommendation system.
- Explore AI-powered insights and automation features.

## 👩‍💻 Author

**Kashish Walecha**

B.Tech – Mechatronics Engineering  
Delhi Skill and Entrepreneurship University

[GitHub Profile](https://github.com/kashish172004)

---

*Developed as part of the SR NEXT Data Analytics Project.*

## Interactive Streamlit Dashboard

The project includes an interactive dashboard built with Streamlit to explore Instagram influencer account data.

### Dashboard Features
- Key performance indicators (total influencers, average followers, countries and categories)
- Filter influencers by country, category and follower segment
- Search influencers by Instagram username
- View individual influencer profiles
- Visualize follower segments, categories and top countries
- Download filtered influencer data as a CSV file
- Basic dataset validation and error handling

### Run the Dashboard

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Start the Streamlit application:

```bash
python -m streamlit run app.py
```

3. Open the local URL displayed in your terminal, usually:

```text
http://localhost:8501
```
## Phase 2 – Influencer Engagement Analytics & Brand Campaign Intelligence

Phase 2 extends the project with post-level engagement analysis and a brand campaign recommendation system.

### Phase 2 Features

- Analyze Instagram post-level likes and comments.
- Calculate post-level engagement rates.
- Calculate average engagement rates for influencers.
- Rank influencers based on engagement performance.
- Generate automated influencer performance insights.
- Compare influencer engagement against the dataset benchmark.
- Recommend influencers based on brand campaign requirements.
- Calculate experimental campaign suitability scores.
- Generate individual influencer recommendation reasons.
- Export campaign recommendations and ranking reports as CSV files.

### Brand Campaign Recommendation

The recommendation engine allows brands to specify:

- Minimum engagement rate
- Maximum follower count
- Preferred influencer category

The system filters eligible influencers and ranks the matches based on campaign criteria.

### Dashboard Enhancements

- Interactive campaign filters
- Campaign performance summary
- Eligible influencer comparison
- Engagement rate bar chart
- Best influencer recommendation
- Downloadable campaign report

### Run the Project

From the project root directory:

```bash
python src/load_posts.py
python -m streamlit run app.py
```

**Note:** Phase 2 currently uses a small synthetic dataset for demonstration and testing. Campaign scores and automated insights are experimental, not validated industry benchmarks.


## Phase 4 – Campaign Tracking & ROI Analytics

The SR NEXT project now includes a campaign tracking and analytics dashboard built with Python, Pandas, and Streamlit.

### Features

- **Campaign ROI Tracking:** Calculates campaign costs, revenue, ROI, and conversion rates.
- **UTM Tracking Analytics:** Analyzes clicks, conversions, and conversion rates.
- **Affiliate Revenue Tracking:** Calculates product sales revenue and influencer commissions.
- **Master Analytics Dashboard:** Combines campaign, UTM, and affiliate analytics in one interface.
- **Influencer Filtering:** Filters dashboard results by individual influencer.
- **CSV Downloads:** Exports campaign, UTM, and affiliate reports.
- **Automated Recommendations:** Provides rule-based campaign performance suggestions.
- **Input Validation:** Checks required dataset columns and handles missing or empty CSV files.

### Technologies Used

- Python
- Pandas
- Streamlit
- CSV
- Git and GitHub

### Run the Dashboard

```bash
python -m streamlit run src/sr_next_master_dashboard.py --server.port 8504
```

Open `http://localhost:8504` in your browser.

### Data Disclaimer

Phase 4 currently uses synthetic demonstration data. ROI calculations, UTM analytics, affiliate revenue, and recommendations are examples for testing and learning. They are not verified real-world campaign results. UTM click analytics require integration with an actual tracking system to collect live events.



## 📸 Project Screenshots

### 1. Master Dashboard
![SR NEXT Dashboard](screenshots/dashboard_overview.png.jpeg)

### 2. UTM Tracking Analytics
![UTM Analytics](screenshots/utm_analytics.png.jpeg)

### 3. Affiliate Revenue Analytics
![Affiliate Analytics](screenshots/affiliate_analytics.png.jpeg)

### 4. Automated Campaign Recommendations
![Campaign Recommendations](screenshots/campaign_recommendations.png.jpeg)