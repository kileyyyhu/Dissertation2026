from django.test import SimpleTestCase
from unittest.mock import patch

from route.algorithms.astar import astar

class AStarTests(SimpleTestCase):

    @patch("route.algorithms.astar.heuristic", return_value = 0)
    def test_path(self, mock_h):

        graph = {
            "GLD": {"AHT": 17,"WOK": 9, "WKM": 31.5},
            "WKM": {"ACT": 14, "GLD": 31.5},
            "ACT": {"AHT": 30,"WKM": 14,"VIR": 9.5},
        }

        result = astar(graph, "GLD", "ACT")

        self.assertEqual(result, ["GLD", "WKM", "ACT"])

    
    @patch("route.algorithms.astar.heuristic", return_value = 0)
    def test_direct_path(self, mock_h):

        graph = {
            "GLD": {"AHT": 17,"WOK": 9, "WKM": 31.5},
            "WOK": {"WAT": 31.2,"GLD": 9},
        }

        result = astar(graph, "GLD", "WOK")

        self.assertEqual(result, ["GLD", "WOK"])

    
    @patch("route.algorithms.astar.heuristic", return_value = 0)
    def test_no_path(self, mock_h):
        graph = {
            "GLD": {"AHT": 17,"WOK": 9, "WKM": 31.5},
            "WOK": {},
            "VIR": {},
        }

        result = astar(graph, "GLD", "VIR")

        self.assertIsNone(result)


    @patch("route.algorithms.astar.heuristic", return_value = 0)
    def test_invalid_nodes(self, mock_h):

        graph = {
            "GLD": {"AHT": 17,"WOK": 9, "WKM": 31.5},
            "WOK": {"WAT": 31.2,"GLD": 9},
        }

        result = astar(graph, "SOU", "WAT")

        self.assertIsNone(result)

    
    @patch("route.algorithms.astar.get_station_location_by_crs")
    def test_heuristic_cache(self, mock_station):

        mock_station.return_value = {
            "lat": 0, 
            "lon": 0
        }

        from route.algorithms.astar import heuristic, heuristic_cache

        heuristic_cache.clear()

        h1 = heuristic("GLD", "ACT")
        h2 = heuristic("GLD", "ACT")

        self.assertEqual(h1, h2)

        self.assertEqual(len(heuristic_cache), 1)

    
    @patch("route.algorithms.astar.heuristic", return_value = 0)
    def test_priority_selection(self, mock_h):

        graph = {
            "GLD": {"AHT": 17,"WOK": 9, "WKM": 31.5},
            "WKM": {"ACT": 14, "GLD": 31.5},
            "ACT": {"AHT": 30,"WKM": 14,"VIR": 9.5},
            "AHT": {"GLD": 17,"ACT": 30}
        }

        result = astar(graph, "GLD", "ACT")

        self.assertEqual(result[0], "GLD")

        self.assertEqual(result[-1], "ACT")

