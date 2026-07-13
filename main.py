# This is a sample Python script.

# Press ⌃R to execute it or replace it with your code.
# Press Double ⇧ to search everywhere for classes, files, tool windows, actions, and settings.


import requests

city = input("Enter a city: ")

# Find the city's coordinates

geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"

geo_response = requests.get(geo_url)

geo_data = geo_response.json()

if "results" not in geo_data:

    print("City not found.")

    exit()

latitude = geo_data["results"][0]["latitude"]

longitude = geo_data["results"][0]["longitude"]

city_name = geo_data["results"][0]["name"]

country = geo_data["results"][0]["country"]

# Get current weather

weather_url = (

    f"https://api.open-meteo.com/v1/forecast?"

    f"latitude={latitude}&longitude={longitude}"

    f"&current=temperature_2m,apparent_temperature,"

    f"wind_speed_10m,weather_code"

)

weather_response = requests.get(weather_url)

weather_data = weather_response.json()

current = weather_data["current"]

print("\n====== Weather Report ======")

print(f"Location: {city_name}, {country}")

print(f"Temperature: {current['temperature_2m']}°C")

print(f"Feels Like: {current['apparent_temperature']}°C")

print(f"Wind Speed: {current['wind_speed_10m']} km/h")



# See PyCharm help at https://www.jetbrains.com/help/pycharm/

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
