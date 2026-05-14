from rest_framework.decorators import api_view
from rest_framework.response import Response

from .services.weather_routePath import get_route_weather

from .services.routeService import get_route

import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = BASE_DIR / "data" / "rail_network.json"


with open(DATA_PATH, "r", encoding="utf-8") as f:
    railNetwork = json.load(f)


@api_view(["POST"])

def route_search(request):

    start = request.data.get("start")
    end = request.data.get("end")
    
    scenario = request.data.get("scenario","scenario1")

    mode = request.data.get("mode", "normal").lower()
    valid_mode = ["normal", "weather_impact"]
    
    if not start or not end:
        return Response({
            "error": "Start and end stations are required"
        }, status=400)
    
    scenario_stations = railNetwork.get(scenario)

    if not scenario_stations:
        return Response({"error": "Invalid scenario"}, status=400)

    if mode not in valid_mode:
        return Response({
            "error": "Invalid mode",
            "valid_modes": valid_mode
        }, status=400)
    
    route = get_route(start, end, scenario, mode)

    if not route:
        return Response({
            "error": "Route not found"
        }, status=404)
    
    stations = route["stations"]

    route_weather = get_route_weather(stations)
    
    
    return Response({
        **route,
        "stations": route_weather
    })

@api_view(["GET"])
def get_scenarios(request):
    return Response({
        "scenarios": list(railNetwork.keys())
    })