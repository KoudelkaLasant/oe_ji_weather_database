from abc import ABC, abstractmethod

from .weather_report import RawWeatherReport, FinalWeatherReport

class WeatherFetcher(ABC):
    @abstractmethod
    def _get(self) -> RawWeatherReport:
        """Get the raw weather forecast from a 3rd-party service. At this stage, agnostic of its format."""
        pass
    @abstractmethod
    def interpret(self) -> FinalWeatherReport:
        """Convert raw weather report into accepted WeatherReport format."""
        pass