from django.test import SimpleTestCase
from route.services.crsSearch import normalise, get_crs, search_latlon_stations, get_csv_station, get_station_location_by_crs

from unittest.mock import patch
from io import StringIO

import sys

class NormaliseTests(SimpleTestCase):
    def test_normalise(self):
        
        result = normalise("Guildford Rail Station")

        self.assertIn("guildford", result)
        self.assertIn("rail", result)
        self.assertIn("station", result)


class GetCRSCodeTests(SimpleTestCase):

    @patch("route.services.crsSearch.station_items", [
        {"NLCDESC": "Guildford Rail Station", "3ALPHA": "GLD"}
    ])
    def test_get_crs_exact_match(self):

        result = get_crs("Guildford Rail Station")

        self.assertEqual(result, "GLD")

    
    @patch("route.services.crsSearch.search_stations")
    def test_get_crs_fuzzy_search(self, mock_search):

        mock_search.return_value = [
            {"name": "Guildford Rail Station", "crs": "GLD"}
        ]

        result = get_crs("Guildford")

        self.assertEqual(result, "GLD")

    
    @patch("route.services.crsSearch.search_stations")
    def test_get_crs_not_found(self, mock_search):

        mock_search.return_value = []

        result = get_crs("Invalid station")

        self.assertIsNone(result)


class StationLatLonLocation(SimpleTestCase):

    def test_search_latlon_stations(self):

        result = search_latlon_stations("Guildford")

        self.assertIsInstance(result, list)


class GetCommonnameStationTests(SimpleTestCase):

    @patch("route.services.crsSearch.search_latlon_stations")
    def test_get_csv_station_commonname(self, mock_search):

        mock_search.return_value = [{
            "name": "Guildford",
            "lat": 51.2370131,
            "lon": -0.5802517,
            "atco": "4000GUILDFD0"
        }]

        result = get_csv_station("Guildford")

        self.assertEqual(result["name"], "Guildford")
        self.assertEqual(result["lat"], 51.2370131)
        self.assertEqual(result["lon"], -0.5802517)


class GetStationLocationViaCRSTests(SimpleTestCase):

    @patch("route.services.crsSearch.crs_to_station_name", {
        "GLD": {
            "name": "Guildford Rail Station", 
            "lat": 51.2370131,
            "lon": -0.5802517,
        }
    })
    def test_get_station_location_by_crs(self):

        result = get_station_location_by_crs("GLD")

        self.assertEqual(result["name"], "Guildford Rail Station")
        self.assertEqual(result["lat"], 51.2370131)
        self.assertEqual(result["lon"], -0.5802517)

    def test_get_station_location_by_crs_missing_crs(self):
        
        result = get_station_location_by_crs("NUL")

        self.assertIsNone(result)


class PrintTests(SimpleTestCase):

    def test_missing_crs_printout(self):

        captured = StringIO()

        sys.stdout = captured

        from route.services.crsSearch import get_crs

        result = get_crs("Invalid station")

        sys.stdout = sys.__stdout__

        self.assertIn("CRS NOT FOUND FOR THIS STATION", captured.getvalue())