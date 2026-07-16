import requests
import pandas as pd
import streamlit as st

API_KEY = "19be474fafb8ac0a1e3b0987d0012448"
CITY = "Bhubaneswar"

url = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"

response = requests.get(url)
data = response.json()

temperature = data["main"]["temp"]
humidity = data["main"]["humidity"]
pressure = data["main"]["pressure"]
weather = data["weather"][0]["description"]

st.title("Real-Time Weather Dashboard")

st.metric("Temperature (°C)", temperature)
st.metric("Humidity (%)", humidity)
st.metric("Pressure (hPa)", pressure)

st.write("Weather:", weather)

df = pd.DataFrame({
    "Parameter": ["Temperature", "Humidity", "Pressure"],
    "Value": [temperature, humidity, pressure]
})

st.bar_chart(df.set_index("Parameter"))
