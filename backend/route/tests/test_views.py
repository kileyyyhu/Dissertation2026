from rest_framework.test import APITestCase
from unittest.mock import patch


from route.views import route_search, get_scenarios

class RouteSearchTests(APITestCase):

    def test_missing_start_end_in_route_search(self):

        response = self.client.post("/api/search/", {
            "start": "",
            "end": "",
        }, format = "json")

        self.assertEqual(response.status_code, 400)

        self.assertIn("error", response.data)

    
    @patch("route.views.get_route")
    def test_route_not_found(self, mock_route):

        mock_route.return_value = None
        
        response = self.client.post("/api/search/", {
            "start": "Guildford",
            "end": "Southampton",
            "scenario": "scenario1"
        }, format = "json")

        self.assertEqual(response.status_code, 404)

        self.assertEqual(response.data["error"], "Route not found")


class InvalidSearchTests(APITestCase):

    def test_invalid_scenario(self):

        response = self.client.post("/api/search/", {
            "start": "Guildford",
            "end": "Ascot",
            "scenario": "invalid_scenario"
        }, format="json")

        self.assertEqual(response.status_code, 400)

        self.assertEqual(response.data["error"], "Invalid scenario")


    def test_invalid_mode(self):

        response = self.client.post("/api/search/", {
            "start": "Guildford",
            "end": "Ascot",
            "scenario": "scenario1",
            "mode": "invalid_mode"
        }, format="json")

        self.assertEqual(response.status_code, 400)
        
        self.assertIn("valid_modes", response.data)


class SuccessRouteSearch(APITestCase):

    @patch("route.views.get_route_weather")
    @patch("route.views.get_route")
    def test_success_route(self, mock_route, mock_weather):

        mock_route.return_value = {
            "mode": "normal",
            "stations": [{"crs": "GLD"}]
        }

        mock_weather.return_value = [
            {"crs": "GLD", "weather": "Cloudy"}
        ]

        response = self.client.post("/api/search/", {
            "start": "Guildford",
            "end": "Ascot",
            "scenario": "scenario1",
            "mode": "normal"
        }, format="json")


        self.assertEqual(response.status_code, 200)

        self.assertEqual(response.data["mode"], "normal")

        self.assertIn("stations", response.data)


class ScenarioTests(APITestCase):

    def test_get_scenarios(self):

        response = self.client.get("/api/scenarios/")

        self.assertEqual(response.status_code, 200)

        self.assertIn("scenarios", response.data)