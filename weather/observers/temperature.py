from dataclasses import dataclass

from weather.core.models import WeatherData
from weather.observers.base import BaseObserver


@dataclass(kw_only=True)
class TemperatureAlert(BaseObserver):
    _threshold: float

    def _on_update(self, data: WeatherData) -> None:
        if data.temperature > self._threshold:
            print(
                f"TemperatureAlert: **Alert! "
                f"Temperature exceeded {self._threshold:.2f}°C: "
                f"{data.temperature:.2f}°C**"
            )
