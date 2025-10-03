import unittest
from io import StringIO
import sys
from src.display import view_weather

class TestDisplay(unittest.TestCase):
    def test_view_weather_none(self):
        captured_output = StringIO()
        sys.stdout = captured_output
        view_weather(None)
        sys.stdout = sys.__stdout__
        self.assertIn("No weather data", captured_output.getvalue())

    def test_view_weather_valid(self):
        data = {
            "city": "TestCity",
            "temperature": 20,
            "humidity": 80,
            "description": "Clear sky"
        }
        captured_output = StringIO()
        sys.stdout = captured_output
        view_weather(data)
        sys.stdout = sys.__stdout__
        self.assertIn("Weather in TestCity", captured_output.getvalue())
        self.assertIn("Temperature: 20 °C", captured_output.getvalue())
        self.assertIn("Humidity: 80%", captured_output.getvalue())
        self.assertIn("Conditions: Clear sky", captured_output.getvalue())

if __name__ == "__main__":
    unittest.main()
