from .metofficeWeatherService import get_weather
from .crsSearch import get_station_location_by_crs
from .weather import WEATHER_CODES, weather_risk_map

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

            risk_level = weather_risk_map.get(condition_code, 1)

            weather_info = {
                "temperature": ts.get("screenTemperature"),
                "condition_code": condition_code,
                "risk_level": risk_level
            }
        except Exception:
            weather_info = {
                "temperature": None,
                "condition_code": None,
                "risk_level": None
            }

        result.append({
            "crs": crs,
            "name": location["name"],
            "lat": lat,
            "lon": lon,
            "weather": {
                "temperature": weather_info["temperature"],
                "condition": WEATHER_CODES.get(weather_info["condition_code"], "Unknown"),
                "risk_level": weather_info["risk_level"]
            }

        })
    
    return result