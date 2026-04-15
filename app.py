import streamlit as st
import pandas as pd
import numpy as np
import joblib
import matplotlib.pyplot as plt

# Title
st.title("🛒 Retail Sales Forecasting & Inventory Optimization")

# Load Data
@st.cache_data
def load_data():
    df = pd.read_csv("../data/retail_data.csv", parse_dates=["Date"])
    return df

df = load_data()

# Sidebar filters
st.sidebar.header("Filters")

# Simulate product/store (since basic dataset)
df["store_id"] = "Store_1"
df["item_id"] = "Item_1"

store = st.sidebar.selectbox("Select Store", df["store_id"].unique())
item = st.sidebar.selectbox("Select Item", df["item_id"].unique())

filtered_df = df[(df["store_id"] == store) & (df["item_id"] == item)]

# Show data
st.subheader("📄 Sales Data")
st.dataframe(filtered_df.tail())

# Plot sales
st.subheader("📈 Sales Trend")

fig, ax = plt.subplots()
ax.plot(filtered_df["date"], filtered_df["qty_sold"])
ax.set_title("Sales Over Time")
st.pyplot(fig)

# Feature Engineering
filtered_df["lag_1"] = filtered_df["qty_sold"].shift(1)
filtered_df["rolling_mean"] = filtered_df["qty_sold"].rolling(7).mean()
filtered_df = filtered_df.dropna()

# Model (simple training inside app)
from sklearn.ensemble import RandomForestRegressor

X = filtered_df[["lag_1", "rolling_mean"]]
y = filtered_df["qty_sold"]

model = RandomForestRegressor()
model.fit(X, y)

# Prediction
filtered_df["prediction"] = model.predict(X)

# Forecast plot
st.subheader("📊 Forecast vs Actual")

fig2, ax2 = plt.subplots()
ax2.plot(filtered_df["date"], filtered_df["qty_sold"], label="Actual")
ax2.plot(filtered_df["date"], filtered_df["prediction"], label="Predicted")
ax2.legend()
st.pyplot(fig2)

# Inventory Section
st.subheader("📦 Inventory Optimization")

on_hand = st.number_input("Current Stock", value=100)
lead_time = st.slider("Lead Time (days)", 1, 30, 7)
service_level = st.slider("Service Level", 0.80, 0.99, 0.95)

# Inventory Calculation
demand = np.mean(filtered_df["prediction"])
std_dev = np.std(filtered_df["prediction"])

z = 1.65  # approx for 95%
safety_stock = z * std_dev
reorder_point = demand + safety_stock
order_qty = max(0, reorder_point - on_hand)

# Display results
st.success("📦 Inventory Recommendation")

col1, col2 = st.columns(2)

col1.metric("Demand", round(demand, 2))
col1.metric("Safety Stock", round(safety_stock, 2))

col2.metric("Reorder Point", round(reorder_point, 2))
col2.metric("Order Quantity", round(order_qty, 2))

# Alert
if on_hand < reorder_point:
    st.error("⚠️ Reorder Required!")
else:
    st.info("✅ Stock Level is Safe")

# Download results
result_df = pd.DataFrame({
    "Demand":[demand],
    "Safety Stock":[safety_stock],
    "ROP":[reorder_point],
    "Order Qty":[order_qty]
})

st.download_button("Download Report", result_df.to_csv(index=False), "inventory_report.csv")