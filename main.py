import requests

geocode_url = "https://geocoding-api.open-meteo.com/v1/search"
weather_url = "https://api.open-meteo.com/v1/forecast"

# Get city name from the user
city = input("Enter City Name:").title()

geocode_params = {
    "name": city,
    "count": 1
}

geocode_response = requests.get(geocode_url, params=geocode_params)
geocode_response.raise_for_status()

geocode_data = geocode_response.json()

if "results" not in geocode_data:
    print("Invalid city name")
    exit()

# Convert city name to latitude and longitude
latitude = geocode_data["results"][0]["latitude"]
longitude = geocode_data["results"][0]["longitude"]

weather_params = {
    "latitude": latitude,
    "longitude": longitude,
    "current": "temperature_2m,wind_speed_10m",
    "timezone": "auto"
}

response = requests.get(weather_url, params = weather_params)
response.raise_for_status()

data = response.json()

time = data["current"]["time"]
timezone = data["timezone"]

current = data["current"]
current_units = data["current_units"]

temperature = current["temperature_2m"]
wind_speed = current["wind_speed_10m"]

temperature_units = current_units["temperature_2m"]
wind_speed_units = current_units["wind_speed_10m"]


print(f"\n======================")
print("   CURRENT WEATHER")
print("======================")
print(f"City        :  {city}")
print(f"Temperature : {temperature} {temperature_units}")
print(f"Wind Speed  : {wind_speed} {wind_speed_units}")
print(f"Time        : {time.replace('T', ' ')}")
print(f"Timezone    : {timezone}")
print("=======================")