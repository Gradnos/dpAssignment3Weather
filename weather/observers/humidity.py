from dataclasses import dataclass

from weather.core.models import WeatherData
from weather.observers.base import BaseObserver


@dataclass(kw_only=True)
class HumidityAlert(BaseObserver):
    _threshold: float

    def _on_update(self, data: WeatherData) -> None:
        if data.humidity > self._threshold:
            print(
                f"HumidityAlert: **Alert! Humidity exceeded "
                f"{self._threshold:.1f}%: {data.humidity}%**"
            )
