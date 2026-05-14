from django.test import SimpleTestCase
from unittest.mock import patch

from route.services.weather_routePath import get_route_weather

class GetRouteWeatherTests(SimpleTestCase):
    @patch("route.services.weather_routePath.get_station_location_by_crs")
    @patch("route.services.weather_routePath.get_weather")

    def test_get_weather_success(self, mock_weather, mock_location):
        mock_location.return_value = {
            "name": "Guildford Rail Station",
            "lat": 51.2370131,
            "lon": -0.5802517
        }

        mock_weather.return_value = {
            "features": [{
                    "properties": {
                        "timeSeries": [{
                            "screenTemperature": 10.89,
                            "significantWeatherCode": 7
                        }]
                    }
                }]
        }

        route = [
            {"crs": "GLD"}
        ]

        result = get_route_weather(route)

        self.assertEqual(len(result), 1)

        self.assertEqual(result[0]["crs"], "GLD")
        self.assertEqual(result[0]["name"], "Guildford Rail Station")
        self.assertEqual(result[0]["lat"], 51.2370131)
        self.assertEqual(result[0]["lon"], -0.5802517)

        self.assertEqual(result[0]["weather"]["temperature"], 10.89)
        self.assertEqual(result[0]["weather"]["condition"], "Cloudy")
        self.assertEqual(result[0]["weather"]["risk_level"], 2)


    @patch("route.services.weather_routePath.get_station_location_by_crs")
    def test_missing_station(self, mock_location):
        mock_location.return_value = None

        route = [{"crs": "Invalid"}]

        result = get_route_weather(route)

        self.assertEqual(result, [])

    
    @patch("route.services.weather_routePath.get_station_location_by_crs")
    @patch("route.services.weather_routePath.get_weather")
    def test_weather_failed_to_fetch(self, mock_weather, mock_location):
        mock_location.return_value = {
            "name": "testStation",
            "lat": 51.1,
            "lon": 0.1,
        }

        mock_weather.return_value = {}

        route = [{"crs": "TES"}]

        result = get_route_weather(route)

        self.assertEqual(result[0]["weather"]["temperature"], None)
        self.assertEqual(result[0]["weather"]["condition"], "Unknown")
        self.assertEqual(result[0]["weather"]["risk_level"], None)