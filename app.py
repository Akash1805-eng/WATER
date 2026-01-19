import streamlit as st
import pandas as pd

st.title("AI-Based Water Demand Forecasting Dashboard")
st.subheader("Campus Water Management System")

# Load data
data = pd.read_csv("water_data.csv")

st.subheader("Water Usage Data")
st.dataframe(data)
st.subheader("Select Campus Area")

area = st.selectbox(
    "Choose area",
    data["area"].unique()
)
filtered_data = data[data["area"] == area]

st.subheader("Filtered Data")
st.dataframe(filtered_data)
latest = filtered_data.iloc[-1]

st.metric(
    label="Predicted Water Demand (Liters)",
    value=int(latest["predicted_demand"]),
    delta=int(latest["predicted_demand"] - latest["actual_demand"])
)
st.subheader("Actual vs Predicted Water Demand")

st.line_chart(
    filtered_data.set_index("date")[["actual_demand", "predicted_demand"]]
)
st.subheader("Pump Schedule Recommendation")

if latest["predicted_demand"] > latest["actual_demand"] * 1.1:
    st.warning("High demand expected. Start pumping early and fill reserve tanks.")
elif latest["predicted_demand"] < latest["actual_demand"] * 0.9:
    st.success("Low demand expected. Reduce pumping to save electricity.")
else:
    st.info("Normal demand expected. Follow regular pumping schedule.")
