
from app.tools.weather_tools import (
    get_current_weather,
    get_weather_forecast
)

print("\n--- CURRENT WEATHER ---")
print(get_current_weather.invoke({"city": "Hyderabad"}))

print("\n--- WEATHER FORECAST ---")
print(get_weather_forecast.invoke({"city": "Hyderabad"}))
