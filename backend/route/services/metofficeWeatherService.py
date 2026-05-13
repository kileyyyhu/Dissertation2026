import requests
import os
from functools import lru_cache
from datetime import datetime, timezone

api_key = os.getenv("MET_OFFICE_API_KEY")

BASE_URL = "https://data.hub.api.metoffice.gov.uk/sitespecific/v0"

HEADERS = {
    "apikey": api_key
}

def req(path, **params):

    url = f"{BASE_URL}{path}"

    r = requests.get(url, headers=HEADERS, params=params)

    if not r.ok:
        raise Exception(r.text)
    
    return r.json()

def get_weather(lat,lon):
    return req(
        "/point/hourly",
        latitude=lat,
        longitude=lon,
        
    )