from django.test import SimpleTestCase
from unittest.mock import patch

from route.services.routeService import build_route_response, build_station_coordinates, station_coords_cache, get_weather_cost,get_route, weather_cache

class RouteServiceTests(SimpleTestCase):

    @patch("route.services.routeService.get_station_location_by_crs")
    def test_build_route_response(self, mock_station):

        mock_station.side_effect = [
            {
                "name": "Guildford Rail Station",
                "lat": 51.2370131,
                "lon": -0.5802517
            },

            {
                "name": "Wokingham Rail Station",
                "lat": 51.41119,
                "lon": -0.84239
            },

            {
                "name": "Ascot Railway Station",
                "lat": 51.40638420481722,
                "lon": -0.6759712811332674
            },
        ]

        path = ["GLD", "WKM", "ACT"]

        result = build_route_response(path)

        self.assertEqual(result[0]["crs"], "GLD")
        self.assertEqual(result[0]["name"], "Guildford Rail Station")

        self.assertEqual(result[1]["crs"], "WKM")
        self.assertEqual(result[1]["name"], "Wokingham Rail Station")

        self.assertEqual(result[2]["crs"], "ACT")
        self.assertEqual(result[2]["name"], "Ascot Railway Station")


    @patch("route.services.routeService.get_station_location_by_crs")
    def test_build_route_response_missing_station(self, mock_station):
        mock_station.side_effect = [
            {
                "name": "Guildford Rail Station",
                "lat": 51.2370131,
                "lon": -0.5802517
            },
            None
        ]

        path = ["GLD", "NUL"]

        result = build_route_response(path)

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["crs"], "GLD")


    @patch("route.services.routeService.get_station_location_by_crs")
    def test_build_station_coordinates(self, mock_station):

        mock_station.side_effect = [
            {"lat": 51.2370131, "lon": -0.5802517},
            {"lat": 51.41119, "lon": -0.84239},
            {"lat": 51.40638420481722, "lon": -0.6759712811332674},
        ]

        graph = {
            "GLD": {},
            "WKM": {},
            "ACT": {}
        }

        station_coords_cache.clear()
        
        result = build_station_coordinates(graph, "scenario1")

        self.assertEqual(result["GLD"], (51.2370131,-0.5802517))
        self.assertEqual(result["WKM"], (51.41119, -0.84239))
        self.assertEqual(result["ACT"], (51.40638420481722,-0.6759712811332674))
        
 
    @patch("route.services.routeService.get_station_location_by_crs")
    def test_station_coordinates_cache(self, mock_station):

        mock_station.return_value = {
            "lat": 51.2370131,
            "lon": -0.5802517
        }

        graph = {
            "GLD": {}
        }

        station_coords_cache.clear()

        build_station_coordinates(graph, "scenario1")
        build_station_coordinates(graph, "scenario1")

        self.assertEqual(mock_station.call_count, 1)

    
    def test_get_weather_cost(self):
        
        graph = {
            "GLD":{
                "WOK": 9
            }
        }

        # Low = 1
        # Med = 2
        # High = 3
        weather_risk = {
            "GLD": 1,
            "WOK": 2
        }

        result = get_weather_cost(graph, weather_risk)

        expected = 9 * (1 + (2**2)*0.4)

        self.assertEqual(result["GLD"]["WOK"], expected)

    
    @patch("route.services.routeService.get_crs")
    def test_invalid_station(self,mock_get_crs):

        mock_get_crs.return_value = None

        result = get_route(
            "Invalid",
            "Guildford Rail Station",
            "scenario1"
        )

        self.assertIsNone(result)

    
    @patch("route.services.routeService.get_crs")
    def test_invalid_scenario(self, mock_get_crs):

        mock_get_crs.side_effect = ["GLD","ACT"]

        result = get_route(
            "Guildford Rail Station",
            "Ascot Railway Station",
            "invalid_scenario"
        )

        self.assertIsNone(result)

    @patch("route.services.routeService.get_crs")
    def test_invalid_mode(self, mock_get_crs):
        mock_get_crs.side_effect = ["GLD","ACT"]

        result = get_route(
            "Guildford Rail Station",
            "Ascot Railway Station",
            "scenario1",
            "invalid_mode"
        )

        self.assertEqual(result["error"], "Invalid mode")

    
    @patch("route.services.routeService.build_route_response")
    @patch("route.services.routeService.astar")
    @patch("route.services.routeService.get_crs")
    def test_normal_route(self, mock_get_crs, mock_astar, mock_build_response):

        mock_get_crs.side_effect = ["GLD", "ACT"]

        mock_astar.return_value = ["GLD", "WKM", "ACT"]

        mock_build_response.return_value = [
            {"crs": "GLD"},
            {"crs": "WKM"},
            {"crs": "ACT"},
        ]

        result = get_route(
            "Guildford Rail Station",
            "Ascot Railway Station",
            "scenario1",
            "normal"
        )

        self.assertEqual(result["mode"], "normal")
        self.assertEqual(result["path"], ["GLD", "WKM", "ACT"])


    @patch("route.services.routeService.build_route_response")
    @patch("route.services.routeService.astar")
    @patch("route.services.routeService.get_crs")
    @patch("route.services.routeService.get_weather_cost")
    @patch("route.services.routeService.get_station_weather_risk_map")
    @patch("route.services.routeService.build_station_coordinates")
    def test_weather_impact_route(self, mock_build_coords,  mock_risk, mock_weather_cost, mock_get_crs,mock_astar, mock_build_response):
        
        weather_cache.clear()

        mock_get_crs.side_effect = ["GLD", "WKM"]

        mock_build_coords.return_value = {}

        mock_risk.return_value = {
            "GLD": 1,
            "WKM": 2
        }

        mock_weather_cost.return_value = {
            "GLD": {
                "WKM": 31.5
            }
        }

        mock_astar.return_value = ["GLD", "WKM"]

        mock_build_response.return_value = []

        result = get_route(
            "Guildford Rail Station",
            "Wokingham Rail Station",
            "scenario1",
            "weather_impact"
        )

        self.assertEqual(result["mode"], "weather_impact")
        self.assertEqual(result["path"], ["GLD", "WKM"])