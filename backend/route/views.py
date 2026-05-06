from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(["POST"])

def route_search(request):
    start = request.data.get("start")
    end = request.data.get("end")
    leavingTime = request.data.get("leavingTime")

    return Response({
        "route": [
            {"name": start},
            {"name": "Transfer"},
            {"name": end},
        ]
    })
