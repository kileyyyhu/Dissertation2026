from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response

from .services.crsSearch import get_crs

@api_view(["POST"])

def route_search(request):
    start = request.data.get("start")
    end = request.data.get("end")
    leavingTime = request.data.get("leavingTime")

    start_crs = get_crs(start)
    end_crs = get_crs(end)
    
    return Response({
        "start": start_crs,
        "end": end_crs,
        "start_crs": start_crs,
        "end_crs": end_crs,
        
        "route": [
            {"name": start, "crs": start_crs},
            {"name": "Transfer"},
            {"name": end, "crs": end_crs},
        ]
    })
