from django.urls import path
from .views import route_search
from .views import get_scenarios
from .views import route_weather_view

urlpatterns = [
    path("search/", route_search),
    path("scenarios/", get_scenarios),
    path("route-weather/", route_weather_view)
]