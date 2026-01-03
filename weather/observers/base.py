from abc import ABC, abstractmethod
from collections import deque
from dataclasses import dataclass, field

from weather.core.models import WeatherData


@dataclass
class BaseObserver(ABC):
    _history: deque[WeatherData] = field(default_factory=lambda: deque(maxlen=3))

    def update(self, data: WeatherData) -> None:
        self._history.append(data)
        self._on_update(data)

    @abstractmethod
    def _on_update(self, data: WeatherData) -> None: ...
