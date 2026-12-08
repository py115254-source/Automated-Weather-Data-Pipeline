# Automated Weather Data Pipeline

A Python project that collects current weather data for five cities using the OpenWeatherMap API.

## Features
- Fetches weather for Nagpur, Amravati, Mumbai, Pune and Delhi.
- Processes API JSON responses using Pandas.
- Saves records in a master CSV file.
- Adds UTC timestamps and prevents duplicate observations.
- Logs pipeline activity and errors.
- Includes automated Pytest tests.
- Supports daily execution at 8:00 AM using Windows Task Scheduler.

## Technologies
Python, Pandas, Requests, python-dotenv, Pytest, OpenWeatherMap API.

## Setup
Install dependencies:

    python -m pip install -r requirements.txt

Create a `.env` file in the project root:

    OPENWEATHER_API_KEY=your_api_key_here

Never upload `.env` or share your API key.

## Run

    python run_pipeline.py

Or on Windows:

    .\run_daily.bat

## Output
- CSV: `data/weather_master.csv`
- Pipeline log: `logs/pipeline.log`
- Scheduler log: `logs/scheduler.log`

## Tests

    python -m pytest -v

## Scheduling
A Windows Task Scheduler task runs the pipeline daily at 8:00 AM.

## Author
Piyush Yadav
GitHub: https://github.com/py115254-source
