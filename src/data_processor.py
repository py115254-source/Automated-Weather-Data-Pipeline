from datetime import datetime, timezone

import pandas as pd


def normalize_weather(data: dict) -> dict:
    """Convert raw weather JSON into a clean, structured record."""
    observation_time = datetime.fromtimestamp(
        data["dt"], tz=timezone.utc
    ).isoformat()

    collected_at = datetime.now(timezone.utc).isoformat()

    return {
        "city": data["name"],
        "country": data["sys"]["country"],
        "latitude": data["coord"]["lat"],
        "longitude": data["coord"]["lon"],
        "observation_time_utc": observation_time,
        "collected_at_utc": collected_at,
        "temperature_c": data["main"]["temp"],
        "feels_like_c": data["main"]["feels_like"],
        "humidity_percent": data["main"]["humidity"],
        "pressure_hpa": data["main"]["pressure"],
        "wind_speed_mps": data["wind"]["speed"],
        "weather_main": data["weather"][0]["main"],
        "weather_description": data["weather"][0]["description"],
        "cloudiness_percent": data["clouds"]["all"],
    }


def create_weather_dataframe(records: list[dict]) -> pd.DataFrame:
    """Convert normalized weather records into a Pandas DataFrame."""
    columns = [
        "city",
        "country",
        "latitude",
        "longitude",
        "observation_time_utc",
        "collected_at_utc",
        "temperature_c",
        "feels_like_c",
        "humidity_percent",
        "pressure_hpa",
        "wind_speed_mps",
        "weather_main",
        "weather_description",
        "cloudiness_percent",
    ]

    return pd.DataFrame(records, columns=columns)
