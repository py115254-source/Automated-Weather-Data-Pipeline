from src.data_processor import create_weather_dataframe, normalize_weather


def sample_weather_data():
    return {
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
        "weather": [
            {"main": "Clouds", "description": "scattered clouds"}
        ],
        "clouds": {"all": 40},
    }


def test_normalize_weather():
    result = normalize_weather(sample_weather_data())

    assert result["city"] == "Nagpur"
    assert result["country"] == "IN"
    assert result["temperature_c"] == 28.5
    assert result["humidity_percent"] == 65
    assert result["weather_main"] == "Clouds"
    assert "observation_time_utc" in result
    assert "collected_at_utc" in result


def test_create_weather_dataframe():
    record = normalize_weather(sample_weather_data())
    dataframe = create_weather_dataframe([record])

    assert len(dataframe) == 1
    assert dataframe.loc[0, "city"] == "Nagpur"
    assert "temperature_c" in dataframe.columns
    assert "humidity_percent" in dataframe.columns


def test_empty_dataframe():
    dataframe = create_weather_dataframe([])

    assert dataframe.empty
    assert len(dataframe.columns) == 14
