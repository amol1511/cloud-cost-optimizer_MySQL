import streamlit as st
import pandas as pd
from db import get_cloud_costs, get_recommendations
from recommender import detect_compute_recommendations, detect_storage_recommendations, summarize_costs

st.set_page_config(page_title="Cloud Optimizer AI", layout="wide")

st.title("💸 Cloud Cost Optimization Tool")
st.write("Connected to a MySQL database for live cloud resource data.")

# Load cloud cost data
df = get_cloud_costs()

if df.empty:
    st.warning("No cloud data found in the database.")
    st.stop()

summary = summarize_costs(df)
col1, col2, col3 = st.columns(3)
col1.metric("Total Monthly Cost (USD)", f"{summary['total_cost']:,.2f}")
col2.metric("Services", str(summary['by_service']['service'].nunique()))
col3.metric("Resources", str(len(df)))

st.markdown("## Cost by Service")
st.bar_chart(summary['by_service'].set_index('service')['cost_usd_total'])

# Recommendations
st.markdown("## Recommendations")
compute_recs = detect_compute_recommendations(df)
storage_recs = detect_storage_recommendations(df)

tab1, tab2 = st.tabs(["Compute Recommendations", "Storage Recommendations"])
with tab1:
    st.dataframe(compute_recs)
with tab2:
    st.dataframe(storage_recs)

st.markdown("---")
st.caption("Powered by MySQL + Streamlit + AI")
