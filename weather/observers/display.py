from dataclasses import dataclass

from weather.core.models import WeatherData
from weather.observers.base import BaseObserver


@dataclass
class WeatherDisplay(BaseObserver):
    def _on_update(self, data: WeatherData) -> None:
        print(
            f"WeatherDisplay: Showing "
            f"Temperature = {data.temperature:.2f}°C, "
            f"Humidity = {data.humidity:.2f}%, "
            f"Wind Speed = {data.wind_speed:.2f} km/h"
        )
