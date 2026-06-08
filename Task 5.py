import streamlit as st
import pandas as pd
import numpy as np

st.title("Sales Dashboard")

# Sample Data
data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May"],
    "Sales": [1200, 1500, 1800, 1700, 2200],
    "Profit": [200, 300, 450, 400, 600]
}

df = pd.DataFrame(data)

st.subheader("Sales Data")
st.write(df)

st.subheader("Sales Chart")
st.line_chart(df.set_index("Month")["Sales"])

st.subheader("Profit Chart")
st.bar_chart(df.set_index("Month")["Profit"])

st.metric("Total Sales", df["Sales"].sum())
st.metric("Total Profit", df["Profit"].sum())