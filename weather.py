"""
Weather App (CLI)
------------------
A simple command-line weather application that fetches real-time
weather data from the OpenWeatherMap API and displays it with
colored terminal output and weather emojis.

Author: You :)
"""

import os
import sys

import requests
from dotenv import load_dotenv
from colorama import init, Fore, Style

# Initialize colorama (needed for Windows terminals to render colors correctly)
init(autoreset=True)

# Load environment variables from the .env file
load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def get_weather_emoji(condition: str) -> str:
    """
    Return an emoji that matches the current weather condition.
    """
    condition = condition.lower()

    emoji_map = {
        "clear": "☀️",
        "clouds": "☁️",
        "rain": "🌧️",
        "drizzle": "🌦️",
        "thunderstorm": "⛈️",
        "snow": "❄️",
        "mist": "🌫️",
        "smoke": "🌫️",
        "haze": "🌫️",
        "dust": "🌫️",
        "fog": "🌫️",
        "sand": "🌫️",
        "ash": "🌫️",
        "squall": "🌬️",
        "tornado": "🌪️",
    }

    return emoji_map.get(condition, "🌡️")


def fetch_weather(city: str):
    """
    Fetch weather data for a given city from OpenWeatherMap.
    Returns a dictionary on success, or None on failure (after
    printing an appropriate error message).
    """
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric",  # Celsius
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=10)
    except requests.exceptions.ConnectionError:
        print(Fore.RED + "❌ No internet connection. Please check your network and try again.")
        return None
    except requests.exceptions.Timeout:
        print(Fore.RED + "❌ The request timed out. Please try again later.")
        return None
    except requests.exceptions.RequestException as e:
        print(Fore.RED + f"❌ An unexpected error occurred while contacting the weather service: {e}")
        return None

    # Handle HTTP-level errors
    if response.status_code == 200:
        return response.json()
    elif response.status_code == 401:
        print(Fore.RED + "❌ Invalid API key. Please check your .env file and make sure your "
                          "OPENWEATHER_API_KEY is correct and active.")
        return None
    elif response.status_code == 404:
        print(Fore.RED + f"❌ City '{city}' not found. Please check the spelling and try again.")
        return None
    else:
        print(Fore.RED + f"❌ Error {response.status_code}: Could not fetch weather data.")
        return None


def display_weather(data: dict):
    """
    Nicely print the weather data to the terminal with colors and emojis.
    """
    city = data.get("name", "Unknown")
    country = data.get("sys", {}).get("country", "")
    main = data.get("main", {})
    weather_list = data.get("weather", [{}])
    wind = data.get("wind", {})

    condition = weather_list[0].get("main", "")
    description = weather_list[0].get("description", "").title()
    emoji = get_weather_emoji(condition)

    temp = main.get("temp")
    feels_like = main.get("feels_like")
    humidity = main.get("humidity")
    pressure = main.get("pressure")
    wind_speed = wind.get("speed")

    print()
    print(Fore.CYAN + Style.BRIGHT + "=" * 45)
    print(Fore.CYAN + Style.BRIGHT + f"  Weather Report for {city}, {country} {emoji}")
    print(Fore.CYAN + Style.BRIGHT + "=" * 45)
    print(Fore.YELLOW + f"  Condition     : {description} {emoji}")
    print(Fore.GREEN + f"  Temperature   : {temp} °C")
    print(Fore.GREEN + f"  Feels Like    : {feels_like} °C")
    print(Fore.BLUE + f"  Humidity      : {humidity} %")
    print(Fore.BLUE + f"  Pressure      : {pressure} hPa")
    print(Fore.MAGENTA + f"  Wind Speed    : {wind_speed} m/s")
    print(Fore.CYAN + Style.BRIGHT + "=" * 45)
    print()


def check_api_key():
    """
    Make sure an API key is actually available before making requests.
    """
    if not API_KEY:
        print(Fore.RED + Style.BRIGHT +
              "❌ No API key found. Please create a .env file with:\n"
              "   OPENWEATHER_API_KEY=your_api_key_here\n")
        sys.exit(1)


def main():
    print(Fore.CYAN + Style.BRIGHT + "\n🌍 Welcome to the CLI Weather App! 🌍\n")

    check_api_key()

    while True:
        city = input(Fore.WHITE + Style.BRIGHT + "Enter a city name: ").strip()

        if not city:
            print(Fore.RED + "⚠️  City name cannot be empty. Please try again.\n")
            continue

        data = fetch_weather(city)

        if data:
            display_weather(data)

        # Ask whether the user wants to continue
        again = input(Fore.WHITE + "Do you want to search another city? (y/n): ").strip().lower()
        print()

        if again not in ("y", "yes"):
            print(Fore.CYAN + Style.BRIGHT + "👋 Thanks for using the Weather App. Goodbye!\n")
            break


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(Fore.CYAN + Style.BRIGHT + "\n\n👋 Interrupted by user. Goodbye!\n")
        sys.exit(0)
