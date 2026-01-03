from typing import Protocol

from weather.core.models import WeatherData


class Observer(Protocol):
    def update(self, data: WeatherData) -> None: ...
