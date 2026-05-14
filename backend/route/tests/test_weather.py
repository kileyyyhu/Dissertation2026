from django.test import SimpleTestCase
from route.services.weather import parse_weather, WEATHER_CACHE, get_cached_weather, get_station_weather_risk_map

class ParseWeatherTests(SimpleTestCase):

    def test_parse_weather_valid(self):
        data = {
            "features": [
                {
                    "properties": {
                        "timeSeries": [
                            {
                                "screenTemperature": 10.89,
                                "significantWeatherCode": 7
                            }
                        ]
                    }
                }
            ]
        }

        result = parse_weather(data)

        self.assertEqual(result["temperature"], 10.89)
        self.assertEqual(result["condition_code"], 7)

    def test_parse_weather_invalid(self):
        result = parse_weather({})

        self.assertEqual(result, {"temperature": None, "condition_code": None})

    def test_missing_keys(self):
        result = parse_weather({"bad": "data"})

        self.assertEqual(result, {
            "temperature": None,
            "condition_code": None
        })

class WeatherCacheTests(SimpleTestCase):

    def test_cache_is_used(self):
        calls = {"count": 0}

        def fake_fetch(lat,lon):
            calls["count"] += 1

            return {
                "features": [{
                    "properties": {
                        "timeSeries": [{
                            "screenTemperature": 10.89,
                            "significantWeatherCode": 7
                        }]
                    }
                }]
            }
        
        WEATHER_CACHE.clear()

        result1 = get_cached_weather(51.2370131, -0.5802517, fake_fetch)
        result2 = get_cached_weather(51.2370131, -0.5802517, fake_fetch)

        self.assertEqual(result1, result2)
        self.assertEqual(calls["count"], 1)

class WeatherRiskMapTests(SimpleTestCase):
    
    def test_station_weather_risk_map(self):
        stations = {
            "Guildford Rail Station": (51.2370131, -0.5802517),
            "Ascot Railway Station": (51.40638420481722, -0.6759712811332674)
        }

        def fake_fetch(lat,lon):
            return {
                "features": [{
                    "properties": {
                        "timeSeries": [{
                            "screenTemperature": 10.89,
                            "significantWeatherCode": 7
                        }]
                    }
                }]
            }
        
        result = get_station_weather_risk_map(stations)

        self.assertIn("Guildford Rail Station", result)
        self.assertIn("Ascot Railway Station", result)

        self.assertEqual(result["Guildford Rail Station"], 2)