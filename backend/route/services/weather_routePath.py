from .crsSearch import get_station_by_crs
from .weather import get_cached_weather, fetch_weather

def get_route_weather(route_crs_list):
    route_with_weather = []

    for crs in route_crs_list:
        # test
        #print("CRS", crs)

        # CRS back to name
        #name = get_station_name_back(crs)

        # test
        #print("NAME: ", name)

        #if not name: 
            #print(f"MISSING NAME FOR CRS: {crs}")
            #continue

        # name to station
        #station = get_station_location(name)
        station = get_station_by_crs(crs)

        # test
        print("STATION: ", station)

        if not station:
            print(f"MISSING STATION FOR CRS: {crs}")
            continue

        lat = station["lat"]
        lon = station["lon"]

        # test
        print(f"{station['name']} ({crs} => lat: {lat}, lon: {lon})")

        weather = get_cached_weather(
            lat,
            lon,
            fetch_weather
        )

        route_with_weather.append({
            "crs": crs,
            "name": station["name"],
            "lat": lat,
            "lon": lon,
            "weather": weather
        })
    # test
    #print("Route CRS list: ", route_crs_list)
    return route_with_weather