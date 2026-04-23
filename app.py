import streamlit as st
import pandas as pd
from scraper import fetch_live_data

st.set_page_config(page_title="Live Tech Tracker", layout="wide")

st.title("🚀 Real-Time Trending Tech News")
st.write("This dashboard scrapes live data to find high-engagement tech discussions.")

if st.button('Refresh Data'):
    data = fetch_live_data()
    df = pd.DataFrame(data)

    # Display Metrics
    st.metric("Articles Found", len(df))

    # Show Table
    st.dataframe(df, use_container_width=True)

    # Visual Chart
    st.bar_chart(df.set_index('title')['votes'])
    # Add a download button for the data
    if not df.empty:
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="Download Data as CSV",
            data=csv,
            file_name='trending_tech_news.csv',
            mime='text/csv',
        )