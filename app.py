import streamlit as st
import pandas as pd

# Set page configuration for mobile-friendly layout
st.set_page_config(page_title="Lough Neagh App", page_icon="💧", layout="centered")

st.title("💧 Lough Neagh Water Quality")
st.write("Monitoring DAERA nearshore sites (Monthly Samples)")

# Load and clean data
@st.cache_data
def load_data():
    df = pd.read_csv("water_data.csv")
    # Clean up any accidental spaces in column headers
    df.columns = df.columns.str.strip()
    df['Date'] = pd.to_datetime(df['Date'])
    return df

df = load_data()

# Sidebar for filtering by station
st.sidebar.header("Filter Options")
station_list = df['Site'].unique()
selected_station = st.sidebar.selectbox("Select a Site:", station_list)

# Filter data for the selected site
filtered_df = df[df['Site'] == selected_station]

st.subheader(f"Current Data: {selected_station}")

# Get the latest reading for the selected site
latest_reading = filtered_df.iloc[-1] 
latest_chl = latest_reading['CHL A']

# --- Alert System ---
if latest_chl >= 50:
    st.error(f"🚨 **HIGH ALGAE ALERT** 🚨\n\nThe latest Chlorophyll-a level is **{latest_chl} µg/L**. This indicates a severe bloom at {selected_station}. Avoid contact with the water.")
elif latest_chl >= 25:
    st.warning(f"⚠️ **MODERATE ALGAE LEVELS** ⚠️\n\nThe latest Chlorophyll-a level is **{latest_chl} µg/L**. Keep an eye on the water.")
else:
    st.success(f"✅ **SAFE LEVELS** ✅\n\nThe latest Chlorophyll-a level is **{latest_chl} µg/L**. No immediate bloom detected.")

# Metrics
col1, col2 = st.columns(2)
col1.metric("Chlorophyll-a (µg/L)", f"{latest_chl}")
col2.metric("Temperature (°C)", f"{latest_reading['TEMP']}")

# Chart
st.subheader("Trend over time (Monthly)")
chart_data = filtered_df.set_index('Date')[['CHL A', 'P(TOT)']]
st.line_chart(chart_data)

# Expandable raw data table
with st.expander("View Raw Data Table"):
    st.dataframe(filtered_df)

st.caption("Data format based on DAERA Lough Neagh Monitoring Parameters.")