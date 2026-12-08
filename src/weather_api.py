import logging
import os

import requests
from dotenv import load_dotenv

load_dotenv()

API_URL = "https://api.openweathermap.org/data/2.5/weather"
REQUEST_TIMEOUT = 15


def fetch_weather(city: str) -> dict:
    """Fetch current weather data for a city."""
    api_key = os.getenv("OPENWEATHER_API_KEY")

    if not api_key:
        raise ValueError(
            "OPENWEATHER_API_KEY is missing. Add it to the .env file."
        )

    if not city or not city.strip():
        raise ValueError("City name cannot be empty.")

    params = {
        "q": city.strip(),
        "appid": api_key,
        "units": "metric",
    }

    try:
        response = requests.get(
            API_URL,
            params=params,
            timeout=REQUEST_TIMEOUT,
        )
        response.raise_for_status()
        data = response.json()

        logging.info("Weather data fetched successfully for %s", city)
        return data

    except requests.exceptions.RequestException as error:
        logging.error("Weather API request failed for %s: %s", city, error)
        raise
