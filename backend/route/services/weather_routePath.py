from .metofficeWeatherService import get_weather
from .crsSearch import get_station_location_by_crs
from .weather import WEATHER_CODES

def get_route_weather(route):
    result = []

    for station in route:

        crs = station["crs"]

        location = get_station_location_by_crs(crs)

        if not location:
            continue

        lat = location["lat"]
        lon = location["lon"]

        raw_weather = get_weather(lat,lon)

        try:
            ts = raw_weather["features"][0]["properties"]["timeSeries"][0]

            condition_code = ts.get("significantWeatherCode")

            weather_info = {
                "temperature": ts.get("screenTemperature"),
                "condition_code": condition_code
            }
        except Exception:
            weather_info = {
                "temperature": None,
                "condition_code": None
            }

        result.append({
            "crs": crs,
            "name": location["name"],
            "lat": lat,
            "lon": lon,
            "weather": {
                "temperature": weather_info["temperature"],
                "condition": WEATHER_CODES.get(weather_info["condition_code"], "Unknown")
            }

        })
    
    return result