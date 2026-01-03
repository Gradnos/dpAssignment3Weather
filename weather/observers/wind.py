from dataclasses import dataclass

from weather.core.models import WeatherData
from weather.observers.base import BaseObserver


@dataclass
class WindSpeedAlert(BaseObserver):
    def _on_update(self, data: WeatherData) -> None:  # noqa: ARG002
        if len(self._history) >= 2:
            prev = self._history[-2].wind_speed
            curr = self._history[-1].wind_speed

            if curr > prev:
                print(
                    f"WindSpeedAlert: **Alert! Wind speed is increasing: "
                    f"{prev:.2f} km/h -> {curr:.2f} km/h**"
                )
