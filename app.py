import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime

# ------------------ PAGE CONFIG ------------------
st.set_page_config(
    page_title="Smart Water Quality Dashboard",
    layout="wide"
)

# ------------------ CUSTOM STYLING ------------------
st.markdown("""
<style>
.big-font {
    font-size:22px !important;
    font-weight:600;
}
.metric-font {
    font-size:28px !important;
    font-weight:700;
}
.section-title {
    font-size:26px !important;
    font-weight:700;
    margin-top:20px;
}
</style>
""", unsafe_allow_html=True)

# ------------------ TITLE ------------------
st.title("🐟 Smart Water Quality Monitoring System")
st.markdown("Real-time monitoring for aquaculture (Catfish Farming)")

# ------------------ SIMULATED DATA ------------------
time_range = pd.date_range(end=datetime.now(), periods=20)

data = pd.DataFrame({
    "Time": time_range,
    "Temperature (°C)": np.random.normal(27, 1, 20),
    "pH": np.random.normal(7, 0.3, 20),
    "Dissolved Oxygen (mg/L)": np.random.normal(6, 0.5, 20),
    "Ammonia (mg/L)": np.random.normal(0.2, 0.05, 20)
})

# ------------------ KEY METRICS ------------------
st.markdown('<p class="section-title">📊 Current Water Conditions</p>', unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Temperature", f"{data['Temperature (°C)'].iloc[-1]:.1f} °C")
col2.metric("pH Level", f"{data['pH'].iloc[-1]:.2f}")
col3.metric("Dissolved Oxygen", f"{data['Dissolved Oxygen (mg/L)'].iloc[-1]:.1f} mg/L")
col4.metric("Ammonia", f"{data['Ammonia (mg/L)'].iloc[-1]:.2f} mg/L")

# ------------------ ALERT SYSTEM ------------------
st.markdown('<p class="section-title">⚠️ System Alerts</p>', unsafe_allow_html=True)

alerts = []

if data["Temperature (°C)"].iloc[-1] > 30:
    alerts.append("High Temperature")
if data["pH"].iloc[-1] < 6.5 or data["pH"].iloc[-1] > 8.5:
    alerts.append("Unsafe pH Level")
if data["Dissolved Oxygen (mg/L)"].iloc[-1] < 5:
    alerts.append("Low Oxygen Level")
if data["Ammonia (mg/L)"].iloc[-1] > 0.3:
    alerts.append("High Ammonia")

if alerts:
    for alert in alerts:
        st.error(alert)
else:
    st.success("All parameters are within safe range")

# ------------------ CHARTS ------------------
st.markdown('<p class="section-title">📈 Trends Over Time</p>', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.subheader("Temperature & pH")
    st.line_chart(data.set_index("Time")[["Temperature (°C)", "pH"]])

with col2:
    st.subheader("Oxygen & Ammonia")
    st.line_chart(data.set_index("Time")[["Dissolved Oxygen (mg/L)", "Ammonia (mg/L)"]])

# ------------------ INTERPRETATION ------------------
st.markdown('<p class="section-title">🧠 System Insight</p>', unsafe_allow_html=True)

st.info("""
- Stable temperature supports optimal catfish growth  
- pH is within acceptable aquaculture range  
- Oxygen levels are sufficient for fish survival  
- Ammonia remains low, indicating good water quality  
""")
