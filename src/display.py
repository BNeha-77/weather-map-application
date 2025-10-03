def view_weather(weather):
    """Display the weather information in readable format."""
    if weather is None:
        print("No weather data to display.")
        return
    print(f"\nWeather in {weather['city']}:")
    print(f"Temperature: {weather['temperature']} °C")
    print(f"Humidity: {weather['humidity']}%")
    print(f"Conditions: {weather['description']}\n")
