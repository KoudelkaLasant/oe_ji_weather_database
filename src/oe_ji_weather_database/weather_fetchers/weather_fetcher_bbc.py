import feedparser
import calendar
from datetime import datetime, timezone

from .weather_fetcher import WeatherFetcher
from .weather_report import RawWeatherReport, FinalWeatherReport

class BBCWeatherFetcher(WeatherFetcher):
    def _get(self) -> RawWeatherReport:
        city_id = 2656737 # BRISTOL
        endpoint = f"https://weather-broker-cdn.api.bbci.co.uk/en/observation/rss/{city_id}"
        results = feedparser.parse(endpoint)
        #TODO: error handling
        return RawWeatherReport(results)
    def interpret(self) -> FinalWeatherReport:
        raw_weather = self._get()
        raw_results = raw_weather.raw_data["entries"][0]["summary"].replace(", ","\n").split("\n")
        parsed_results = {}
        for entry in raw_results:
            if ":" not in entry:
                continue
            parsed_results[entry.split(": ")[0]] = entry.split(": ")[1].split("°")[0]
        parsed_results["epoch_time"] = int(calendar.timegm(raw_weather.raw_data["entries"][0]["published_parsed"]))
        return FinalWeatherReport(
            temperature_centigrade = parsed_results["Temperature"],
            wind_speed_mph = parsed_results["Wind Speed"].replace("mph",""),
            wind_direction = parsed_results["Wind Direction"],
            humidity_percentage = parsed_results["Humidity"].replace("%",""),
            pressure_mb = parsed_results["Pressure"].replace("mb",""),
            visibility = parsed_results["Visibility"],
            epoch_time_utc = parsed_results["epoch_time"],
            readable_timestamp = datetime.fromtimestamp(parsed_results["epoch_time"], tz=timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
        )