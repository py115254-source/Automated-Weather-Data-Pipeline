import pandas as pd

import src.pipeline as pipeline
from src.data_processor import normalize_weather


def sample_record():
    weather = {
        "name": "Nagpur",
        "sys": {"country": "IN"},
        "coord": {"lat": 21.1458, "lon": 79.0882},
        "dt": 1796724000,
        "main": {
            "temp": 28.5,
            "feels_like": 30.2,
            "humidity": 65,
            "pressure": 1012,
        },
        "wind": {"speed": 3.5},
        "weather": [{"main": "Clouds", "description": "scattered clouds"}],
        "clouds": {"all": 40},
    }
    return normalize_weather(weather)


def test_save_weather_data(tmp_path, monkeypatch):
    output_file = tmp_path / "weather_master.csv"
    monkeypatch.setattr(pipeline, "OUTPUT_FILE", output_file)
    monkeypatch.setattr(pipeline, "DATA_DIR", tmp_path)

    record = sample_record()
    saved_count = pipeline.save_weather_data([record])

    assert saved_count == 1
    assert output_file.exists()

    saved_data = pd.read_csv(output_file)
    assert len(saved_data) == 1
    assert saved_data.loc[0, "city"] == "Nagpur"


def test_duplicate_observation_is_not_added(tmp_path, monkeypatch):
    output_file = tmp_path / "weather_master.csv"
    monkeypatch.setattr(pipeline, "OUTPUT_FILE", output_file)
    monkeypatch.setattr(pipeline, "DATA_DIR", tmp_path)

    record = sample_record()

    first_count = pipeline.save_weather_data([record])
    second_count = pipeline.save_weather_data([record])

    saved_data = pd.read_csv(output_file)

    assert first_count == 1
    assert second_count == 0
    assert len(saved_data) == 1
