import requests
import pandas as pd

API_KEY = "your_api_key_here"
LAT = 11.41
LON = 76.87

url = (
    f"https://api.openweathermap.org/data/2.5/onecall?"
    f"lat={LAT}&lon={LON}&exclude=minutely,hourly,alerts&units=metric&appid={API_KEY}"
)

response = requests.get(url)
data = response.json()

daily_rain = []

for day in data["daily"]:
    rain = day.get("rain", 0)
    daily_rain.append({
        "Date": pd.to_datetime(day["dt"], unit="s"),
        "Rainfall_mm": rain,
        "Temp_C": day["temp"]["day"],
        "Humidity": day["humidity"]
    })

df = pd.DataFrame(daily_rain)
df.to_csv("kotagiri_daily_weather.csv", index=False)

print(df)
