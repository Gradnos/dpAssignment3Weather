import random

from weather.observers.humidity import HumidityAlert
from weather.observers.temperature import TemperatureAlert
from weather.observers.wind import WindSpeedAlert
from weather.simulation.simulation import WeatherSimulation


def run_simulation() -> None:
    sim = WeatherSimulation()

    sim.schedule_add(4, TemperatureAlert(_threshold=random.uniform(30, 35)), "temp")
    sim.schedule_add(5, WindSpeedAlert(), "wind")
    sim.schedule_add(6, HumidityAlert(_threshold=random.uniform(75, 90)), "humidity")
    sim.schedule_remove(8, "humidity")

    sim.run()


if __name__ == "__main__":
    run_simulation()
