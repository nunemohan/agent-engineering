
import requests
from langchain_core.tools import tool


GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"


def get_coordinates(city: str):
    """Convert a city name into geographic coordinates."""

    response = requests.get(
        GEOCODING_URL,
        params={
            "name": city,
            "count": 1,
            "language": "en",
            "format": "json"
        },
        timeout=10
    )

    response.raise_for_status()
    data = response.json()

    results = data.get("results", [])

    if not results:
        raise ValueError(f"City not found: {city}")

    location = results[0]

    return {
        "name": location["name"],
        "latitude": location["latitude"],
        "longitude": location["longitude"],
        "country": location.get("country", "Unknown")
    }


@tool
def get_current_weather(city: str) -> str:
    """Get the current weather conditions for a city."""

    try:
        location = get_coordinates(city)

        response = requests.get(
            WEATHER_URL,
            params={
                "latitude": location["latitude"],
                "longitude": location["longitude"],
                "current": (
                    "temperature_2m,"
                    "relative_humidity_2m,"
                    "apparent_temperature,"
                    "precipitation,"
                    "weather_code,"
                    "wind_speed_10m"
                ),
                "timezone": "auto"
            },
            timeout=10
        )

        response.raise_for_status()
        data = response.json()
        current = data["current"]

        return (
            f"Weather in {location['name']}, {location['country']}:\n"
            f"Temperature: {current['temperature_2m']}°C\n"
            f"Feels like: {current['apparent_temperature']}°C\n"
            f"Humidity: {current['relative_humidity_2m']}%\n"
            f"Wind speed: {current['wind_speed_10m']} km/h\n"
            f"Precipitation: {current['precipitation']} mm\n"
            f"Weather code: {current['weather_code']}"
        )

    except (requests.RequestException, ValueError, KeyError) as error:
        return f"Unable to retrieve weather: {error}"


@tool
def get_weather_forecast(city: str) -> str:
    """Get the weather forecast for the next three days in a city."""

    try:
        location = get_coordinates(city)

        response = requests.get(
            WEATHER_URL,
            params={
                "latitude": location["latitude"],
                "longitude": location["longitude"],
                "daily": (
                    "temperature_2m_max,"
                    "temperature_2m_min,"
                    "precipitation_probability_max,"
                    "weather_code"
                ),
                "forecast_days": 3,
                "timezone": "auto"
            },
            timeout=10
        )

        response.raise_for_status()
        data = response.json()
        daily = data["daily"]

        forecast = [
            f"Weather forecast for {location['name']}, "
            f"{location['country']}:"
        ]

        for i, date in enumerate(daily["time"]):
            forecast.append(
                f"{date}: "
                f"Min {daily['temperature_2m_min'][i]}°C, "
                f"Max {daily['temperature_2m_max'][i]}°C, "
                f"Rain probability "
                f"{daily['precipitation_probability_max'][i]}%"
            )

        return "\n".join(forecast)

    except (requests.RequestException, ValueError, KeyError) as error:
        return f"Unable to retrieve forecast: {error}"


weather_tools = [
    get_current_weather,
    get_weather_forecast
]
