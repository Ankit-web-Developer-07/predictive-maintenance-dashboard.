import streamlit as st
import pandas as pd
import numpy as np
import random
from streamlit_autorefresh import st_autorefresh

st.set_page_config(
    page_title="Predictive Maintenance",
    page_icon="⚙️",
    layout="wide"
)

st_autorefresh(interval=5000, key="refresh")

st.sidebar.title("⚙️ System Status")
st.sidebar.success("Producer Running")
st.sidebar.info("Dashboard Online")
st.sidebar.warning("Alert Threshold: 70%")

st.markdown("""
# ⚙️ Industrial Predictive Maintenance System
### Real-Time Monitoring & Failure Prediction
""")

temperature = random.randint(60, 100)
vibration = round(random.uniform(1, 8), 2)
pressure = random.randint(90, 140)
rpm = random.randint(1200, 2200)
current = random.randint(20, 60)

c1, c2, c3, c4, c5 = st.columns(5)

c1.metric("🌡 Temperature", f"{temperature} °C")
c2.metric("📈 Vibration", f"{vibration}")
c3.metric("⚡ Pressure", f"{pressure} PSI")
c4.metric("🔄 RPM", f"{rpm}")
c5.metric("🔋 Current", f"{current} A")

risk = (
    temperature / 100 +
    vibration / 10
) / 2

st.subheader("🚨 Failure Prediction")

st.progress(min(risk, 1.0))

st.metric(
    "Failure Probability",
    f"{risk*100:.1f}%"
)

if risk > 0.70:
    st.error("🚨 High Failure Risk Detected")
elif risk > 0.50:
    st.warning("⚠️ Maintenance Recommended")
else:
    st.success("✅ System Healthy")

st.subheader("📊 Live Sensor Trends")

chart_data = pd.DataFrame(
    np.random.randint(
        60,
        100,
        size=(30, 3)
    ),
    columns=[
        "Temperature",
        "Pressure",
        "RPM"
    ]
)

st.line_chart(chart_data)

st.subheader("📋 Machine Status")

status_df = pd.DataFrame({
    "Machine": ["MCH-101", "MCH-102", "MCH-103"],
    "Health": ["Healthy", "Warning", "Critical"],
    "Probability": [
        f"{random.randint(20,50)}%",
        f"{random.randint(50,70)}%",
        f"{random.randint(70,95)}%"
    ]
})

st.dataframe(
    status_df,
    use_container_width=True
)
