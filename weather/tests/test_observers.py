from weather.core.models import WeatherData
from weather.observers.display import WeatherDisplay
from weather.observers.humidity import HumidityAlert
from weather.observers.temperature import TemperatureAlert
from weather.observers.wind import WindSpeedAlert


class TestTemperatureAlert:
    def test_threshold_boundary(self) -> None:
        alert = TemperatureAlert(_threshold=30.0)

        alert.update(WeatherData(temperature=29.99, humidity=50.0, wind_speed=10.0))
        alert.update(WeatherData(temperature=30.0, humidity=50.0, wind_speed=10.0))
        alert.update(WeatherData(temperature=30.01, humidity=50.0, wind_speed=10.0))

        assert len(alert._history) == 3

    def test_history_maintained(self) -> None:
        alert = TemperatureAlert(_threshold=30.0)

        data1 = WeatherData(temperature=25.0, humidity=50.0, wind_speed=10.0)
        data2 = WeatherData(temperature=35.0, humidity=60.0, wind_speed=15.0)
        data3 = WeatherData(temperature=28.0, humidity=55.0, wind_speed=12.0)

        alert.update(data1)
        alert.update(data2)
        alert.update(data3)

        assert len(alert._history) == 3
        assert alert._history[0] == data1
        assert alert._history[1] == data2
        assert alert._history[2] == data3

    def test_history_max_length(self) -> None:
        alert = TemperatureAlert(_threshold=30.0)

        for i in range(5):
            alert.update(
                WeatherData(temperature=20.0 + i, humidity=50.0, wind_speed=10.0)
            )

        assert len(alert._history) == 3
        assert alert._history[0].temperature == 22.0
        assert alert._history[-1].temperature == 24.0


class TestHumidityAlert:
    def test_threshold_boundary(self) -> None:
        alert = HumidityAlert(_threshold=70.0)

        alert.update(WeatherData(temperature=25.0, humidity=69.99, wind_speed=10.0))
        alert.update(WeatherData(temperature=25.0, humidity=70.0, wind_speed=10.0))
        alert.update(WeatherData(temperature=25.0, humidity=70.01, wind_speed=10.0))

        assert len(alert._history) == 3

    def test_history_order(self) -> None:
        alert = HumidityAlert(_threshold=70.0)

        data1 = WeatherData(temperature=25.0, humidity=60.0, wind_speed=10.0)
        data2 = WeatherData(temperature=25.0, humidity=80.0, wind_speed=10.0)
        data3 = WeatherData(temperature=25.0, humidity=75.0, wind_speed=10.0)

        alert.update(data1)
        alert.update(data2)
        alert.update(data3)

        assert alert._history[0].humidity == 60.0
        assert alert._history[1].humidity == 80.0
        assert alert._history[2].humidity == 75.0


class TestWindSpeedAlert:
    def test_requires_two_data_points(self) -> None:
        alert = WindSpeedAlert()

        alert.update(WeatherData(temperature=25.0, humidity=50.0, wind_speed=20.0))
        assert len(alert._history) == 1

    def test_compares_consecutive_readings(self) -> None:
        alert = WindSpeedAlert()

        alert.update(WeatherData(temperature=25.0, humidity=50.0, wind_speed=10.0))
        alert.update(WeatherData(temperature=25.0, humidity=50.0, wind_speed=15.0))

        assert alert._history[-2].wind_speed == 10.0
        assert alert._history[-1].wind_speed == 15.0

    def test_detects_no_change(self) -> None:
        alert = WindSpeedAlert()

        alert.update(WeatherData(temperature=25.0, humidity=50.0, wind_speed=20.0))
        alert.update(WeatherData(temperature=25.0, humidity=50.0, wind_speed=20.0))

        assert alert._history[-2].wind_speed == alert._history[-1].wind_speed

    def test_history_limited_to_three(self) -> None:
        alert = WindSpeedAlert()

        for i in range(5):
            alert.update(
                WeatherData(temperature=25.0, humidity=50.0, wind_speed=10.0 + i)
            )

        assert len(alert._history) == 3
        assert alert._history[0].wind_speed == 12.0
        assert alert._history[-1].wind_speed == 14.0


class TestWeatherDisplay:
    def test_stores_data_in_history(self) -> None:
        display = WeatherDisplay()

        data1 = WeatherData(temperature=20.0, humidity=50.0, wind_speed=10.0)
        data2 = WeatherData(temperature=25.0, humidity=60.0, wind_speed=15.0)

        display.update(data1)
        display.update(data2)

        assert len(display._history) == 2
        assert display._history[0] == data1
        assert display._history[1] == data2

    def test_history_fifo(self) -> None:
        display = WeatherDisplay()

        for i in range(5):
            display.update(
                WeatherData(temperature=20.0 + i, humidity=50.0, wind_speed=10.0)
            )

        assert len(display._history) == 3
        assert display._history[0].temperature == 22.0

    def test_receives_exact_data(self) -> None:
        display = WeatherDisplay()
        data = WeatherData(
            temperature=25.123456, humidity=65.987654, wind_speed=12.345678
        )

        display.update(data)

        assert display._history[0].temperature == 25.123456
        assert display._history[0].humidity == 65.987654
        assert display._history[0].wind_speed == 12.345678
