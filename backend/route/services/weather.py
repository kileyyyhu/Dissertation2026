import time
import os
import requests

WEATHER_CACHE = {}
# 30 mins
CACHE_TTL = 60*30

def get_cached_weather(lat, lon, fetch_function):
    key = f"{round(lat,4)},{round(lon,4)}"
    #f"{lat:.4f},{lon:.4f}"
    now = time.time()

    if key in WEATHER_CACHE:
        data, timestamp = WEATHER_CACHE[key]

        if now - timestamp < CACHE_TTL:
            return data
    
    data = fetch_function(lat, lon)
    
    if isinstance(data, dict):
        WEATHER_CACHE[key] = (data, now)

    return data

def fetch_weather(lat,lon):

    api_key = os.getenv("MET_OFFICE_API_KEY")
    if not api_key:
        return {"error": "Missing API key"}
    
    url = "https://data.hub.api.metoffice.gov.uk/sitespecific/v0/point"

    try:

        headers = {
            "apikey": api_key
        }

        params = {
            "latitude": lat,
            "longitude": lon
        }

        response = requests.get(
            url,
            headers=headers,
            params=params,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        try:
            rep = data["SiteRep"]["DV"]["Location"]["Period"][0]["Rep"][0]

            return{
                "temperature": rep.get("T"),
                "weather_code": rep.get("W"),
                "wind_speed": rep.get("S"),
            }
        except Exception:
            return {"error": "Invalid weather format"}
    except requests.RequestException as e:
        return {"error": str(e)}
    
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
    14: "Thunder shower"
}