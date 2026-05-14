import json
import copy
from pathlib import Path
from .crsSearch import get_crs, get_station_location_by_crs
from ..algorithms.astar import astar
from .weather import get_station_weather_risk_map

BASE_DIR = Path(__file__).resolve().parents[2]

DATA_PATH = BASE_DIR / "data" / "rail_network.json"

with open(DATA_PATH, "r", encoding="utf-8") as f:
    railNetwork = json.load(f)

station_coords_cache = {}
weather_cache = {}

def build_station_coordinates(graph,scenario):

    if scenario in station_coords_cache:
        return station_coords_cache[scenario]
    
    coords = {}

    for node in graph.keys():
        station = get_station_location_by_crs(node)
    
        if station:
            coords[node] = (station["lat"], station["lon"])
    
    station_coords_cache[scenario] = coords

    return coords

def build_route_response(path):
    result = []

    if not path:
        return result
    
    for crs in path:
        station = get_station_location_by_crs(crs)

        if not station:
            continue

        result.append({
            "crs": crs,
            "name": station["name"],
            "lat": station["lat"],
            "lon": station["lon"]
        })
    
    return result

def get_weather_cost(graph,station_risk):

    new_route = {}

    for node, edges in graph.items():
        new_route[node] = {}

        for neighbor, cost in edges.items():
            risk = max(
                station_risk.get(node, 1),
                station_risk.get(neighbor, 1)
            )

            weather_penalty = 1 + (risk ** 2) * 0.4

            # weather level
            new_route[node][neighbor] = cost * weather_penalty
    
    return new_route

# Normal = only consider the edge cost
# Alternative = also consider the weather condition (edge cost + weather risk)
def get_route(start, end, scenario, mode = "normal"):

    # Get station CRS code
    start_crs = get_crs(start)
    end_crs = get_crs(end)

    if not start_crs or not end_crs:
        return None

    # load scenario network graph
    rail_network = railNetwork.get(scenario)

    if not rail_network:
        return None

    if mode == "normal":
        normal_path = astar(rail_network, start_crs, end_crs)
        return {
            "mode": mode,
            "path": normal_path,
            "stations": build_route_response(normal_path) if normal_path else []
            
        }
    
    elif mode == "weather_impact":
    
        cache_key = f"{scenario}"

        if cache_key in weather_cache:
            weather_risk = weather_cache[cache_key]

        else:
            station_coords = build_station_coordinates(rail_network, scenario)

            weather_risk = get_station_weather_risk_map(station_coords)

            weather_cache[cache_key] = copy.deepcopy(weather_risk)

        weather_graph = get_weather_cost(rail_network, weather_risk)

        alter_path = astar(weather_graph, start_crs, end_crs)

        return {
            "mode": mode,
            "path": alter_path,
            "stations": build_route_response(alter_path) if alter_path else []
        }

    return {
        "error": "Invalid mode"
    }

