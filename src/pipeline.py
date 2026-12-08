import logging
from pathlib import Path

import pandas as pd

from src.data_processor import create_weather_dataframe, normalize_weather
from src.weather_api import fetch_weather


BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
LOG_DIR = BASE_DIR / "logs"

OUTPUT_FILE = DATA_DIR / "weather_master.csv"
LOG_FILE = LOG_DIR / "pipeline.log"

CITIES = ["Nagpur", "Amravati", "Mumbai", "Pune", "Delhi"]


def setup_logging():
    """Configure file and console logging."""
    LOG_DIR.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        handlers=[
            logging.FileHandler(LOG_FILE, encoding="utf-8"),
            logging.StreamHandler(),
        ],
        force=True,
    )


def save_weather_data(records: list[dict]) -> int:
    """Save weather records and remove duplicate observations."""
    if not records:
        return 0

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    new_data = create_weather_dataframe(records)

    if OUTPUT_FILE.exists():
        existing_data = pd.read_csv(OUTPUT_FILE)
        existing_data = existing_data.drop_duplicates(
            subset=["city", "observation_time_utc"],
            keep="last",
        )
    else:
        existing_data = pd.DataFrame(columns=new_data.columns)

    combined_data = pd.concat(
        [existing_data, new_data],
        ignore_index=True,
    )

    combined_data = combined_data.drop_duplicates(
        subset=["city", "observation_time_utc"],
        keep="last",
    )

    added_count = len(combined_data) - len(existing_data)

    combined_data.to_csv(OUTPUT_FILE, index=False)

    return max(added_count, 0)


def main():
    """Run the weather collection pipeline for all configured cities."""
    setup_logging()
    logging.info("Weather pipeline started.")

    records = []

    for city in CITIES:
        try:
            weather_data = fetch_weather(city)
            records.append(normalize_weather(weather_data))

        except Exception:
            logging.exception("Failed to process weather data for %s", city)

    if records:
        added_count = save_weather_data(records)
        logging.info("New records saved: %s", added_count)
        logging.info("CSV location: %s", OUTPUT_FILE)
    else:
        logging.error("No weather records were collected.")

    logging.info("Weather pipeline finished.")


if __name__ == "__main__":
    main()
