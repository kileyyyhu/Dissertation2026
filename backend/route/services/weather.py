import time
import os
import requests

WEATHER_CACHE = {}
# 30 mins
CACHE_TTL = 60*30

# MET OFFICE WEATHERE DATA CODES
WEATHER_CODES = {
    0: "Clear night",
    1: "Sunny",
    2: "Partly cloudy",
    3: "Partly cloudy",
    4: "Not used",
    5: "Mist",
    6: "Fog",
    7: "Cloudy",
    8: "Overcast",
    9: "Light rain shower",
    10: "Rain shower",
    11: "Heavy rain shower",
    12: "Sleet shower",
    13: "Snow shower",
    14: "Thunder shower",
    15: "Drizzle",
    16: "Light rain",
    17: "Heavy rain",
    18: "Light snow",
    19: "Heavy snow",
    20: "Light sleet",
    21: "Heavy sleet",
    22: "Light snow shower",
    23: "Heavy snow shower",
    24: "Thunderstorm",
}

# Low: 1
# Medium: 2
# High: 3

# weather_condition_id : level of impact
# based on WEATHER_CODES
# impact level based on report
weather_risk_map = {
    0: 1,
    1: 1,
    2: 1,
    3: 1,
    5: 1,
    6: 2,
    7: 2,
    8: 2,
    9: 2,
    10: 2,
    11: 3,
    12: 3,
    13: 3,
    14: 3,
    15: 2,
    16: 2,
    17: 3,
    18: 2,
    19: 3,
    20: 2,
    21: 3,
    22: 2,
    23: 3,
    24: 3
}

def parse_weather(data):
    try:
        ts = data["features"][0]["properties"]["timeSeries"][0]

        return {
            "temperature": ts.get("screenTemperature"),
            "condition_code": ts.get("significantWeatherCode")
        }
    
    except Exception:
        return {
            "temperature": None,
            "condition_code": None
        }
    
def get_cached_weather(lat, lon, fetch_function):

    key = f"{round(lat,3)},{round(lon,3)}"

    now = time.time()

    if key in WEATHER_CACHE:
        data, timestamp = WEATHER_CACHE[key]

        if now - timestamp < CACHE_TTL:
            return data
    
    data = fetch_function(lat, lon)
    
    parsed = parse_weather(data)

    if isinstance(parsed, dict):
        WEATHER_CACHE[key] = (parsed, now)

    return parsed

def fetch_weather(lat,lon):

    api_key = os.getenv("MET_OFFICE_API_KEY")

    if not api_key:
        return {"error": "Missing API key"}
    
    url = "https://data.hub.api.metoffice.gov.uk/sitespecific/v0/point"

    res = requests.get(
        url,
        headers={"apikey": api_key},
        params={"latitude": lat, "longitude":lon}
    )

    if not res.ok:
        return{"error": res.text}
    
    return res.json()

def get_station_weather_risk_map(station_coordinates):
    station_risk = {}

    for station, (lat,lon) in station_coordinates.items():
        weather = get_cached_weather(lat,lon, fetch_weather)

        if not isinstance(weather, dict):
            risk = 1
        else:
            condition_code = weather.get("condition_code")
            risk = weather_risk_map.get(condition_code, 1)

        station_risk[station] = risk

    return station_risk

