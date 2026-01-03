from dataclasses import dataclass

from weather.core.models import WeatherData
from weather.core.station import WeatherStation


@dataclass
class DummyObserver:
    called: bool = False

    def update(self, data: WeatherData) -> None:  # noqa: ARG002
        self.called = True


def test_observer_is_notified() -> None:
    station = WeatherStation()
    observer = DummyObserver()
    station.add_observer(observer)

    station.set_weather(WeatherData(25, 50, 10))
    assert observer.called


def test_removed_observer_not_called() -> None:
    station = WeatherStation()
    observer = DummyObserver()
    station.add_observer(observer)
    station.remove_observer(observer)

    station.set_weather(WeatherData(25, 50, 10))
    assert not observer.called
