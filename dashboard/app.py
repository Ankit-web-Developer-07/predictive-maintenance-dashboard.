import streamlit as st
import pandas as pd
import time


st.markdown("""
# ⚙️ Industrial Predictive Maintenance System
### Real-Time Monitoring & Failure Prediction
""")



st.sidebar.title("System Status")

st.sidebar.success("Producer Running")

st.sidebar.info("Dashboard Online")

st.sidebar.warning("Alert Threshold: 70%")


st.set_page_config(
    page_title="Predictive Maintenance",
    page_icon="⚙️",
    layout="wide"
)

st.markdown("""
<style>
.big-title {
    text-align:center;
    color:#00E5FF;
    font-size:45px;
    font-weight:bold;
}
</style>
""", unsafe_allow_html=True)

st.markdown(
    '<h1 class="big-title"> Real-Time Predictive Maintenance Dashboard</h1>',
    unsafe_allow_html=True
)

refresh = st.empty()

while True:

    try:

        df = pd.read_csv("../sensor_data.csv")

        if len(df) == 0:
            st.warning("Waiting for sensor data...")
            time.sleep(2)
            continue

        latest = df.iloc[-1]

        with refresh.container():

            c1, c2, c3, c4 = st.columns(4)

            c1.metric(
                "🌡 Temperature",
                f"{latest['temperature']} °C"
            )

            c2.metric(
                "📈 Vibration",
                f"{latest['vibration']}"
            )

            c3.metric(
                "⚡ Pressure",
                f"{latest['pressure']} PSI"
            )

            c4.metric(
                "🔄 RPM",
                f"{latest['rpm']}"
            )

          
            st.markdown("---")

            risk = min(
                (
                    latest["temperature"]/100 +
                    latest["vibration"]/10
                ) / 2,
                1.0
            )

            st.subheader("🚨 Failure Prediction")

            st.progress(risk)

            st.metric(
                "Failure Probability",
                f"{risk*100:.1f}%"
            )

            if risk > 0.70:
                st.error(
                    "🚨 CRITICAL ALERT: Machine Failure Risk High"
                )
            elif risk > 0.50:
                st.warning(
                    "⚠️ Warning: Maintenance Recommended"
                )
            else:
                st.success(
                    "✅ System Healthy"
                )

            st.markdown("---")

            st.subheader("📊 Live Sensor Trends")

            st.line_chart(
                df[
                    [
                        "temperature",
                        "vibration",
                        "pressure"
                    ]
                ].tail(50)
            )

            st.subheader("📋 Latest Records")

            st.dataframe(
                df.tail(10),
                use_container_width=True
            )

        time.sleep(5)

    except Exception as e:
        st.error(f"Error: {e}")
        break
