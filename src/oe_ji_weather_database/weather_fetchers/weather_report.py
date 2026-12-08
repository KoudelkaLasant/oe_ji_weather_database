from dataclasses import dataclass
from typing import Dict, Any

@dataclass
class RawWeatherReport():
    """A container for whatever the initial result of fetching a weather report is
    (could be a JSON object with too much information)."""
    raw_data : Any

@dataclass
class FinalWeatherReport():
    """Final weather reports reflect an agreed-upon set of data.
    (Must conform to whatever agreed standard has been laid out for weather reports)."""
    temperature_centigrade: float
    wind_speed_mph: float
    wind_direction: str
    humidity_percentage: float
    pressure_mb: float
    visibility: str
    epoch_time_utc: int
    readable_timestamp : str