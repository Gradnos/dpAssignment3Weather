from dataclasses import dataclass, field

from weather.core.models import WeatherData
from weather.core.observer import Observer


@dataclass
class WeatherStation:
    _observers: list[Observer] = field(default_factory=list)
    _data: WeatherData | None = None

    def add_observer(self, observer: Observer) -> None:
        self._observers.append(observer)

    def remove_observer(self, observer: Observer) -> None:
        self._observers.remove(observer)

    def set_weather(self, data: WeatherData) -> None:
        self._data = data
        self._notify()

    def _notify(self) -> None:
        if self._data is None:
            return

        for observer in list(self._observers):
            observer.update(self._data)
