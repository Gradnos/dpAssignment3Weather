import random
from dataclasses import dataclass, field
from enum import Enum

from weather.core.models import WeatherData
from weather.core.observer import Observer
from weather.core.station import WeatherStation
from weather.observers.display import WeatherDisplay


class Action(Enum):
    ADD = "add"
    REMOVE = "remove"


@dataclass
class ObserverAction:
    week: int
    action: Action
    key: str
    observer: Observer | None


@dataclass
class WeatherSimulation:
    total_weeks: int = 20
    station: WeatherStation = field(default_factory=WeatherStation)
    active_observers: dict[str, Observer] = field(default_factory=dict)
    schedule: list[ObserverAction] = field(default_factory=list)

    def __post_init__(self) -> None:
        self.station.add_observer(WeatherDisplay())

    def schedule_add(self, week: int, observer: Observer, key: str) -> None:
        self.schedule.append(ObserverAction(week, Action.ADD, key, observer))

    def schedule_remove(self, week: int, key: str) -> None:
        self.schedule.append(ObserverAction(week, Action.REMOVE, key, None))

    def _add_observer(self, obs: Observer, key: str) -> None:
        self.station.add_observer(obs)
        self.active_observers[key] = obs
        print(f"Added: {obs.__class__.__name__}")

    def _remove_observer(self, key: str) -> None:
        if key in self.active_observers:
            obs = self.active_observers.pop(key)
            self.station.remove_observer(obs)
            print(f"Removed: {obs.__class__.__name__}")

    def _process_week(self, week: int) -> None:
        for action in filter(lambda a: a.week == week, self.schedule):
            if action.action == Action.ADD and action.observer:
                self._add_observer(action.observer, action.key)
            elif action.action == Action.REMOVE:
                self._remove_observer(action.key)

    def _gen_weather(self) -> WeatherData:
        return WeatherData(
            temperature=random.uniform(25, 45),
            humidity=random.uniform(60, 95),
            wind_speed=random.uniform(10, 35),
        )

    def run(self) -> None:
        for week in range(1, self.total_weeks + 1):
            print(f"\n---\nWeek {week}:")
            self._process_week(week)
            self.station.set_weather(self._gen_weather())
