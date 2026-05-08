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

        return response.json()
    
    except requests.RequestException as e:
        return {"error": str(e)}