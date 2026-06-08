import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Customer Segmentation Dashboard")

st.title("Customer Segmentation Dashboard")

df = pd.read_csv("customer_segments.csv")

st.subheader("Customer Dataset")
st.dataframe(df)

st.subheader("Cluster Distribution")
st.bar_chart(df["Cluster"].value_counts())

st.subheader("Customer Segments")

fig, ax = plt.subplots(figsize=(8,6))

scatter = ax.scatter(
    df["Annual Income (k$)"],
    df["Spending Score (1-100)"],
    c=df["Cluster"]
)

ax.set_xlabel("Annual Income (k$)")
ax.set_ylabel("Spending Score (1-100)")
ax.set_title("Customer Segmentation")

st.pyplot(fig)