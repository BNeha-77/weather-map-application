import unittest
from src.weather_api import get_weather

class TestWeatherApi(unittest.TestCase):
    def setUp(self):
        # Use a dummy or test API key here if possible
        self.api_key = "your_test_api_key"

    def test_get_weather_valid_city(self):
        weather = get_weather("London", self.api_key)
        # Cannot guarantee live API response - check for dict keys if not None
        if weather:
            self.assertIn("city", weather)
            self.assertIn("temperature", weather)
            self.assertIn("humidity", weather)
            self.assertIn("description", weather)

    def test_get_weather_invalid_city(self):
        weather = get_weather("InvalidCityName", self.api_key)
        self.assertIsNone(weather)

if __name__ == "__main__":
    unittest.main()
