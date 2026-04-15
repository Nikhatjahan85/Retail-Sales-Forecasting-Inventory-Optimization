import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Title
st.title("🛒 Retail Dashboard")

# Load Data
data = pd.read_csv("data/retail_data.csv", parse_dates=['Date'])

st.subheader("📊 Data Preview")
st.write(data)

# Sidebar filter
st.sidebar.header("Filter")
start_date = st.sidebar.date_input("Start Date", data['Date'].min())
end_date = st.sidebar.date_input("End Date", data['Date'].max())

# Filter data
filtered_data = data[(data['Date'] >= pd.to_datetime(start_date)) & 
                     (data['Date'] <= pd.to_datetime(end_date))]

# Metrics
st.subheader("📌 Key Metrics")
col1, col2 = st.columns(2)

col1.metric("Total Sales", int(filtered_data['Sales'].sum()))
col2.metric("Average Sales", round(filtered_data['Sales'].mean(), 2))

# Line Chart - Sales
st.subheader("📈 Sales Trend")
st.line_chart(filtered_data.set_index('Date')['Sales'])

# Line Chart - Inventory
st.subheader("📦 Inventory Trend")
st.line_chart(filtered_data.set_index('Date')['Inventory'])

# Matplotlib Chart (Combined)
st.subheader("📊 Sales vs Inventory")

fig, ax = plt.subplots()
ax.plot(filtered_data['Date'], filtered_data['Sales'], label='Sales')
ax.plot(filtered_data['Date'], filtered_data['Inventory'], label='Inventory')
ax.legend()

st.pyplot(fig)