# Design Notes for Weather Map Application

- Used OpenWeatherMap API (free tier) for current weather data.
- The app uses a menu-driven CLI interface for simplicity.
- API access is abstracted in `weather_api.py`.
- Weather display logic separated in `display.py`.
- Input validation centralized in `utils.py`.
- Considered extensibility for GUI or web interface later.
- Error handling for HTTP errors and invalid user inputs.
- Tests include basic unit tests for main functionalities.
