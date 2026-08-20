import streamlit as st
import pandas as pd
import joblib
import os
import plotly.express as px
import folium
from streamlit_folium import st_folium

from src.recommendations import generate_recommendations


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="CityPulse AI",
    page_icon="🏙️",
    layout="wide"
)


# ==========================================
# PROJECT PATHS
# ==========================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_PATH = os.path.join(
    BASE_DIR,
    "data",
    "city_data.csv"
)

MODEL_PATH = os.path.join(
    BASE_DIR,
    "model",
    "citypulse_model.pkl"
)


# ==========================================
# LOAD DATA AND MODEL
# ==========================================

data = pd.read_csv(DATA_PATH)

model = joblib.load(MODEL_PATH)


# ==========================================
# HEADER
# ==========================================

st.title("🏙️ CityPulse AI")

st.subheader(
    "Smart City Intelligence & Prediction System"
)

st.write(
    "CityPulse AI analyzes urban conditions using "
    "Machine Learning and provides city risk predictions, "
    "health scores and intelligent recommendations."
)

st.divider()


# ==========================================
# CITY DASHBOARD
# ==========================================

st.header("📊 City Dashboard")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "🏙️ Cities",
    data["city"].nunique()
)

col2.metric(
    "🚦 Avg Traffic",
    f"{data['traffic_density'].mean():.1f}"
)

col3.metric(
    "🌫️ Avg Air Quality",
    f"{data['air_quality'].mean():.1f}"
)

col4.metric(
    "🚑 Total Accidents",
    int(data["accidents"].sum())
)

st.divider()


# ==========================================
# CITY RISK SUMMARY
# ==========================================

st.header("⚠️ City Risk Summary")


def calculate_risk(complaints):

    if complaints >= 50:
        return "HIGH"

    elif complaints >= 30:
        return "MEDIUM"

    else:
        return "LOW"


risk_data = data.copy()

risk_data["risk_level"] = risk_data[
    "public_complaints"
].apply(calculate_risk)


high_risk = (
    risk_data["risk_level"] == "HIGH"
).sum()

medium_risk = (
    risk_data["risk_level"] == "MEDIUM"
).sum()

low_risk = (
    risk_data["risk_level"] == "LOW"
).sum()


col1, col2, col3 = st.columns(3)

col1.metric(
    "🔴 High Risk Cities",
    high_risk
)

col2.metric(
    "🟠 Medium Risk Cities",
    medium_risk
)

col3.metric(
    "🟢 Low Risk Cities",
    low_risk
)


risk_chart = pd.DataFrame({
    "Risk Level": [
        "HIGH",
        "MEDIUM",
        "LOW"
    ],
    "Number of Cities": [
        high_risk,
        medium_risk,
        low_risk
    ]
})


fig_risk = px.pie(
    risk_chart,
    names="Risk Level",
    values="Number of Cities",
    title="City Risk Distribution"
)

st.plotly_chart(
    fig_risk,
    use_container_width=True
)

st.divider()


# ==========================================
# CITY OVERVIEW
# ==========================================

st.header("📋 City Overview")

st.dataframe(
    data,
    use_container_width=True
)

st.divider()


# ==========================================
# TRAFFIC ANALYSIS
# ==========================================

st.header("🚦 Traffic Analysis")

fig1 = px.bar(
    data,
    x="city",
    y="traffic_density",
    title="Traffic Density by City"
)

st.plotly_chart(
    fig1,
    use_container_width=True
)


# ==========================================
# AIR QUALITY ANALYSIS
# ==========================================

st.header("🌫️ Air Quality Analysis")

fig2 = px.bar(
    data,
    x="city",
    y="air_quality",
    title="Air Quality Index by City"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)


# ==========================================
# ACCIDENT ANALYSIS
# ==========================================

st.header("🚑 Accident Analysis")

fig3 = px.bar(
    data,
    x="city",
    y="accidents",
    title="Accidents by City"
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

st.divider()


# ==========================================
# CITY RISK MAP
# ==========================================

st.header("🗺️ City Risk Map")

st.write(
    "Click a city marker to view detailed city information."
)


city_map = folium.Map(
    location=[22.5, 78.9],
    zoom_start=5
)


for _, row in data.iterrows():

    risk = calculate_risk(
        row["public_complaints"]
    )


    if risk == "HIGH":

        marker_color = "red"

    elif risk == "MEDIUM":

        marker_color = "orange"

    else:

        marker_color = "green"


    popup_text = f"""
    <b>🏙️ {row['city']}</b><br><br>

    ⚠️ Risk Level: <b>{risk}</b><br>

    🚦 Traffic: {row['traffic_density']}<br>

    🌫️ Air Quality: {row['air_quality']}<br>

    🚑 Accidents: {row['accidents']}<br>

    🌧️ Rainfall: {row['rainfall']} mm<br>

    🌡️ Temperature: {row['temperature']} °C<br>

    📢 Public Complaints: {row['public_complaints']}
    """


    folium.Marker(

        location=[
            row["latitude"],
            row["longitude"]
        ],

        popup=folium.Popup(
            popup_text,
            max_width=300
        ),

        tooltip=f"{row['city']} - {risk} RISK",

        icon=folium.Icon(
            color=marker_color,
            icon="info-sign"
        )

    ).add_to(city_map)


st_folium(
    city_map,
    width=1200,
    height=550
)

st.divider()


# ==========================================
# DETAILED CITY ANALYSIS
# ==========================================

st.header("🔎 Detailed City Analysis")


selected_city = st.selectbox(
    "Select a city",
    data["city"].unique()
)


city_data = data[
    data["city"] == selected_city
].iloc[0]


col1, col2, col3, col4 = st.columns(4)


col1.metric(
    "🚦 Traffic",
    city_data["traffic_density"]
)

col2.metric(
    "🌫️ Air Quality",
    city_data["air_quality"]
)

col3.metric(
    "🚑 Accidents",
    city_data["accidents"]
)

col4.metric(
    "📢 Complaints",
    city_data["public_complaints"]
)


city_complaints = city_data[
    "public_complaints"
]


if city_complaints >= 50:

    st.error(
        f"🚨 {selected_city}: HIGH RISK"
    )

elif city_complaints >= 30:

    st.warning(
        f"⚠️ {selected_city}: MEDIUM RISK"
    )

else:

    st.success(
        f"✅ {selected_city}: LOW RISK"
    )


city_chart_data = pd.DataFrame({

    "Metric": [
        "Traffic",
        "Air Quality",
        "Accidents",
        "Rainfall",
        "Public Complaints"
    ],

    "Value": [
        city_data["traffic_density"],
        city_data["air_quality"],
        city_data["accidents"],
        city_data["rainfall"],
        city_data["public_complaints"]
    ]
})


fig_city = px.bar(
    city_chart_data,
    x="Metric",
    y="Value",
    title=f"{selected_city} City Conditions"
)


st.plotly_chart(
    fig_city,
    use_container_width=True
)

st.divider()


# ==========================================
# CITY HEALTH SCORE
# ==========================================

st.header("🏙️ City Health Score")


def calculate_health_score(row):

    score = 100

    score -= (
        row["traffic_density"] * 0.20
    )

    score -= (
        row["air_quality"] * 0.15
    )

    score -= (
        row["accidents"] * 2
    )

    score -= (
        row["rainfall"] * 0.10
    )

    score = max(
        0,
        min(100, score)
    )

    return round(score, 2)


health_data = data.copy()


health_data["health_score"] = (
    health_data.apply(
        calculate_health_score,
        axis=1
    )
)


st.dataframe(

    health_data[
        [
            "city",
            "health_score",
            "traffic_density",
            "air_quality",
            "accidents"
        ]
    ].sort_values(
        "health_score",
        ascending=False
    ),

    use_container_width=True
)


fig_health = px.bar(

    health_data.sort_values(
        "health_score",
        ascending=True
    ),

    x="health_score",

    y="city",

    orientation="h",

    title="City Health Score"
)


st.plotly_chart(
    fig_health,
    use_container_width=True
)

st.divider()


# ==========================================
# AI CITY RISK PREDICTION
# ==========================================

st.header("🤖 AI City Risk Prediction")


col1, col2 = st.columns(2)


with col1:

    temperature = st.number_input(
        "🌡️ Temperature (°C)",
        min_value=-10.0,
        max_value=60.0,
        value=30.0
    )

    rainfall = st.number_input(
        "🌧️ Rainfall (mm)",
        min_value=0.0,
        max_value=500.0,
        value=5.0
    )

    traffic = st.slider(
        "🚦 Traffic Density",
        min_value=0,
        max_value=100,
        value=70
    )


with col2:

    air_quality = st.number_input(
        "🌫️ Air Quality Index",
        min_value=0.0,
        max_value=500.0,
        value=120.0
    )

    accidents = st.number_input(
        "🚑 Number of Accidents",
        min_value=0,
        max_value=100,
        value=5
    )


# ==========================================
# PREDICTION BUTTON
# ==========================================

if st.button(
    "🔮 Predict City Risk",
    use_container_width=True
):

    features = [[

        temperature,
        rainfall,
        traffic,
        air_quality,
        accidents

    ]]


    prediction = model.predict(
        features
    )[0]


    st.subheader(
        "📈 Prediction Result"
    )


    st.success(
        f"Predicted Public Complaints: {prediction:.2f}"
    )


    st.subheader(
        "⚠️ City Risk Level"
    )


    if prediction >= 50:

        st.error(
            "🚨 HIGH CITY RISK"
        )

        st.warning(
            "Immediate city-level attention is recommended."
        )


    elif prediction >= 30:

        st.warning(
            "⚠️ MEDIUM CITY RISK"
        )

        st.info(
            "Monitor traffic, pollution and accident conditions."
        )


    else:

        st.success(
            "✅ LOW CITY RISK"
        )

        st.info(
            "Current city conditions appear relatively stable."
        )


    # ======================================
    # AI RECOMMENDATIONS
    # ======================================

    st.subheader(
        "💡 AI Recommendations"
    )


    recommendations = generate_recommendations(

        temperature,
        rainfall,
        traffic,
        air_quality,
        accidents

    )


    for recommendation in recommendations:

        st.write(
            recommendation
        )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "CityPulse AI • Smart City Intelligence Platform"
)