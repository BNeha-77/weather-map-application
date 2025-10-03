def validate_city_name(city):
    """Validate the city name input."""
    if not city or not city.strip():
        print("City name cannot be empty.")
        return False
    if any(char.isdigit() for char in city):
        print("City name should not contain numbers.")
        return False
    return True
