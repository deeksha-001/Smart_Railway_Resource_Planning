import streamlit as st
import pandas as pd
import joblib
import plotly.express as px
import math
from sklearn.preprocessing import LabelEncoder


# -----------------------------
# Load Dataset
# -----------------------------

df = pd.read_csv("data/railway_data.csv")

# Encode Route
le = LabelEncoder()
df["Route_encoded"] = le.fit_transform(df["Route"])

# Load trained model
model = joblib.load("models/demand_model.pkl")


# -----------------------------
# Recommendation Function
# -----------------------------

import math

def recommend_coaches(passengers, capacity):

    if passengers > capacity:

        extra_passengers = passengers - capacity

        extra_coaches = math.ceil(extra_passengers / 72)

        return f"⚠ Add {extra_coaches} additional coaches to reduce overcrowding."

    return "✅ Current capacity is sufficient."


# -----------------------------
# App Title
# -----------------------------

st.title("🚆 Smart Railway Resource Planning System")

st.write(
    "Predict passenger demand and optimize railway resource allocation using data and machine learning."
)


# =====================================================
# 1️⃣ Passenger Demand Prediction (FIRST)
# =====================================================

st.header("🔮 Passenger Demand Prediction")


route = st.selectbox("Select Route", df["Route"].unique())

hour = st.slider("Hour of Travel", 0, 23)

weekend = st.selectbox("Weekend", [0, 1])

holiday = st.selectbox("Holiday", [0, 1])

capacity = st.number_input("Train Capacity", 500, 1500, step=50)


if st.button("Predict Demand"):

    route_encoded = df[df["Route"] == route]["Route_encoded"].iloc[0]

    features = pd.DataFrame(
    [[route_encoded, hour, weekend, holiday, capacity]],
    columns=["Route_encoded","Hour","Weekend","Holiday","Capacity"]
)
    prediction = model.predict(features)[0]

    st.subheader("Predicted Passenger Demand")

    st.metric("Passengers", int(prediction))

    st.metric("Train Capacity", capacity)
    st.metric("Predicted Passengers", int(prediction))

    # -----------------------------
    # Coach Recommendation
    # -----------------------------

    rec = recommend_coaches(prediction, capacity)

    st.subheader("🚆 Resource Recommendation")

    st.write(rec)

    # -----------------------------
    # Peak Travel Alert
    # -----------------------------

    avg_demand = df["Passenger_Count"].mean()

    if prediction > avg_demand * 1.2:

        st.warning(
            "⚠ Peak Travel Period Detected. Consider adding additional trains or coaches."
        )



# =====================================================
# 2️⃣ Passenger Demand Analysis (SECOND)
# =====================================================

st.header("📊 Passenger Demand Analysis")


# -----------------------------
# Demand by Route
# -----------------------------

st.subheader("Passenger Demand by Route")

route_demand = df.groupby("Route")["Passenger_Count"].mean().reset_index()

fig1 = px.bar(
    route_demand,
    x="Route",
    y="Passenger_Count",
    color="Passenger_Count",
    title="Average Passenger Demand by Route",
)

st.plotly_chart(fig1)


# -----------------------------
# Demand by Hour
# -----------------------------

st.subheader("Passenger Demand by Hour")

hour_demand = df.groupby("Hour")["Passenger_Count"].mean().reset_index()

fig2 = px.line(
    hour_demand,
    x="Hour",
    y="Passenger_Count",
    title="Passenger Demand by Hour",
)

st.plotly_chart(fig2)


# -----------------------------
# Platform Usage
# -----------------------------

st.subheader("Platform Usage")

platform_usage = df["Platform"].value_counts().reset_index()
platform_usage.columns = ["Platform", "Trains"]

fig3 = px.bar(
    platform_usage,
    x="Platform",
    y="Trains",
    title="Platform Utilization",
)

st.plotly_chart(fig3)


# =====================================================
# Footer
# =====================================================

st.write("---")

st.write(
    "Smart Railway Resource Planning System | Built using Python, Pandas, ML, and Streamlit"
)