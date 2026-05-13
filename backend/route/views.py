from rest_framework.decorators import api_view
from rest_framework.response import Response

from .services.crsSearch import get_crs
from .services.routeService import astar
from .services.weather_routePath import get_route_weather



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
    # hardcode issue here
    scenario = request.data.get("scenario","scenario1")

    start_crs = get_crs(start)
    end_crs = get_crs(end)
    
    if not start_crs or not end_crs:
        return Response({"error": "Invalid station"}, status=400)
    
    scenario_stations = railNetwork.get(scenario)

    if not scenario_stations:
        return Response({"error": "Invalid scenario"}, status=400)
    
    route = astar(scenario_stations, start_crs, end_crs)
    
    return Response({
        "start": start,
        "end": end,
        "start_crs": start_crs,
        "end_crs": end_crs,
        "scenario": scenario,
        "route": route
        
    })

@api_view(["GET"])
def get_scenarios(request):
    return Response({
        "scenarios": list(railNetwork.keys())
    })

@api_view(["POST"])
def route_weather_view(request):
    data = request.data

    start = data.get("start")
    end = data.get("end")

    scenario = data.get("scenario", "scenario1").strip().lower()

    start_crs = get_crs(start)
    end_crs = get_crs(end)

    if not start_crs or not end_crs:
        return Response({"error": "Invalid station"}, status=400)
    
    scenario_stations = railNetwork.get(scenario)
    
    if not scenario_stations:
        return Response({
            "error": "Invalid scenario",
            "available": list(railNetwork.keys()),
            "received": scenario
        }, status=400)
    

    route = astar(scenario_stations, start_crs, end_crs)

    if not route:
        return Response({
            "error": "Route not found",
            "start_crs": start_crs,
            "end_crs": end_crs,
            "scenario": scenario
            
            }, status=404)
    
    route_weather = get_route_weather(route)

    return Response({
        "route": route_weather
    })
