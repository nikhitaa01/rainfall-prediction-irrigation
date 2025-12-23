import requests
API_KEY = "YOUR_API_KEY"
LAT = 45.4404
LON = 12.3160

url = f"https://api.openweathermap.org/data/2.5/weather?lat={LAT}&lon={LON}&appid={API_KEY}"

response = requests.get(url)

print("Status Code:", response.status_code)
print(response.json())
