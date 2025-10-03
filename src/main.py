import os
from weather_api import get_weather
from display import view_weather
from utils import validate_city_name

def menu():
    print("===== Weather Map Application =====")
    print("1. Get Weather by City")
    print("2. Exit")

def main():
    api_key = os.getenv("OPENWEATHER_API_KEY")
    if not api_key:
        print("Please set your OpenWeatherMap API key in the environment variable 'OPENWEATHER_API_KEY'.")
        return

    while True:
        menu()
        choice = input("Enter your choice: ").strip()
        if choice == '1':
            city = input("Enter city name: ").strip()
            if validate_city_name(city):
                weather = get_weather(city, api_key)
                view_weather(weather)
        elif choice == '2':
            print("Exiting application. Goodbye!")
            break
        else:
            print("Invalid choice, please select 1 or 2.")

if __name__ == "__main__":
    main()
