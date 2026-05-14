from django.test import SimpleTestCase
from unittest.mock import patch, MagicMock

from route.services.metofficeWeatherService import req

class metofficeReqTests(SimpleTestCase):

    @patch("route.services.metofficeWeatherService.requests.get")
    def test_req_success(self, mock_get):

        mock_response = MagicMock()

        mock_response.ok = True

        mock_response.json.return_value = {"weather": "ok"}

        mock_get.return_value = mock_response

        result = req("/point/hourly", latitude = 51.2370131, longitude = -0.5802517)

        self.assertEqual(result, {"weather": "ok"})

        mock_get.assert_called_once()

    
    @patch("route.services.metofficeWeatherService.requests.get")
    def test_req_fail(self, mock_get):

        mock_response = MagicMock()

        mock_response.ok = False

        mock_response.text = "API error"

        mock_get.return_value = mock_response

        with self.assertRaises(Exception) as context:
            req("/point/hourly", latitude = 51.2370131, longitude = -0.5802517)

        self.assertEqual(str(context.exception), "API error")


    @patch("route.services.metofficeWeatherService.req")
    def test_get_weather(self, mock_req):

        mock_req.return_value = {"result": "ok"}

        from route.services.metofficeWeatherService import get_weather

        result  = get_weather(51.2370131,-0.5802517)

        self.assertEqual(result, {"result": "ok"})

        mock_req.assert_called_once_with(
            "/point/hourly",
            latitude = 51.2370131,
            longitude = -0.5802517
        )


    @patch("route.services.metofficeWeatherService.requests.get")
    @patch.dict("os.environ", {}, clear = True)
    def test_missing_api_key(self, mock_get):

        from route.services.metofficeWeatherService import req

        mock_response = MagicMock()

        mock_response.ok = True

        mock_response.json.return_value = {}

        mock_get.return_value = mock_response

        result = req("/point/hourly", latitude = 51.2370131, longitude = -0.5802517)

        self.assertEqual(result, {})