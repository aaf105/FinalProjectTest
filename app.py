# Author: Ana Clara Fernandes and Annie Larson
# OPAN 3257 · Team 1 · Track H · Washington, D.C. Airbnb dashboard
# Data: Inside Airbnb (Washington, D.C., scrape date 2026-09-19), https://insideairbnb.com/get-the-data/ (CC BY 4.0)
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Team 1 · D.C. Airbnb Dashboard", layout="wide")

# Load the file exported from section 5 of the notebook
metrics = pd.read_csv("data/metrics.csv")
kpis = metrics[metrics["metric"] == "kpi"]
ranking = metrics[metrics["metric"] == "ranking"]
trend = metrics[metrics["metric"] == "trend"].copy()
trend["label"] = pd.to_datetime(trend["label"])

st.title("Washington, D.C. Airbnb: Supply, Pricing and Host Performance")
st.write("Team 1: Ana Clara Fernandes and Annie Larson. "
         "'Unavailable' means a night is booked or blocked by the host, measured over the next 90 days after the 2026-09-19 scrape.")

# 1. Headline numbers
st.header("Headline numbers")
cols = st.columns(len(kpis))
for col, (_, row) in zip(cols, kpis.iterrows()):
    col.metric(row["label"], f"{row['value']:g}")

# 2. Ranking and 3. Trend
left, right = st.columns(2)
with left:
    st.header("Most supply-constrained large neighborhoods")
    st.caption("% of nights unavailable in the next 90 days (citywide rate: 39.7%)")
    st.bar_chart(ranking, x="label", y="value", x_label="Neighborhood", y_label="% nights unavailable", sort="-value")
with right:
    st.header("Daily share of listings unavailable")
    st.caption("First nine nights after the scrape. The peaks on Friday 25 and Saturday 26 show the weekend effect.")
    st.line_chart(trend, x="label", y="value", x_label="Date", y_label="% listings unavailable")

# 4. Recommendations
st.header("Recommendations to the COO")
st.markdown("""
1. **Recruit new hosts in the most supply-constrained large neighborhoods** (Capitol Hill, Shaw, Union Station, Dupont Circle).
   *Success metric:* their share of unavailable nights moves toward the citywide rate. *Owner:* host acquisition team, next 2 quarters.
2. **Coach regular hosts toward Superhost status.** Superhost entire homes are 7.5 percentage points fuller and earn about 2.9 times as many reviews.
   *Success metric:* Superhost share and occupancy rise among coached hosts. *Owner:* host success team, next 2 quarters.
3. **Update pricing guidance for the cheapest listings in each neighborhood.** They are 11.1 points fuller than the next price tier but earn less per available night.
   *Success metric:* revenue per available night rises without a large drop in occupancy. *Owner:* pricing team, next 4 quarters.
4. **Encourage higher weekend prices where weekend demand is strongest** (e.g. Columbia Heights, Edgewood).
   *Success metric:* weekend revenue per listing rises while weekend occupancy holds. *Owner:* pricing team, next quarter.
""")
st.caption("Caveats: unavailable nights include host blocks, prices are a single snapshot, and these results are associations, not proof of cause.")
