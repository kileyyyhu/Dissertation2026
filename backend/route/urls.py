from django.urls import path
from .views import get_scenarios,route_search

urlpatterns = [
    path("search/", route_search),
    path("scenarios/", get_scenarios),
]