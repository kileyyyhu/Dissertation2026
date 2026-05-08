from django.urls import path
from .views import route_search
from .views import get_scenarios

urlpatterns = [
    path("search/", route_search),
    path("scenarios/", get_scenarios)
]