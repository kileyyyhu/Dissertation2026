from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response

from .services.crsSearch import get_crs
from .services.routeService import astar
from .services.weather_routePath import get_route_weather

from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator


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

    # test
    #print("RAW START:", start)
    #print("RAW END:", end)
    #print("START RAW:",start, "=> CRS", start_crs)
    #print("END RAW:",end, "=> CRS", end_crs)
    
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
    #scenario = data.get("scenario", "scenario1")

    scenario = data.get("scenario", "scenario1").lower().strip()
    
    print("SCENARIO SELECT: ", scenario)
    print("AVAILABLE SCENARIOs: ", railNetwork.keys())
    start_crs = get_crs(start)
    end_crs = get_crs(end)

    if not start_crs or not end_crs:
        return Response({"error": "Invalid station"}, status=400)
    
    scenario_stations = railNetwork.get(scenario)

    #if not scenario_stations:
        #return Response({"error": "Invalid scenario"}, status=400)
    
    if scenario_stations is None:
        return Response({
            "error": "Invalid scenario",
            "available": list(railNetwork.keys()),
            "received": scenario
        }, status=400)
    
    # test
    print("START CRS", start_crs)
    print("END CRS", end_crs)

    print("START EXISTS", start_crs in scenario_stations)
    print("END EXISTS", end_crs in scenario_stations)

    if(start_crs in scenario_stations):
        print("START CONNECTIONS:", scenario_stations[start_crs])
    
    if(end_crs in scenario_stations):
        print("END CONNECTIONS", scenario_stations[end_crs])
        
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
        #"start": start,
        #"end": end,
        #"scenario": scenario,
        #"route": route_weather
    })
