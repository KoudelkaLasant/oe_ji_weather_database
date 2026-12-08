from dataclasses import asdict
from pathlib import Path
import argparse

from weather_fetchers.weather_fetcher_bbc import BBCWeatherFetcher
from database_handlers.database_handler_EX1 import DatabaseHandlerEX1
from clocks.clock import clock

def run():
    parser = argparse.ArgumentParser()
    parser.add_argument("--debug", action="store_true")
    args = parser.parse_args()

    save_location = Path(__file__).parents[2] / "example_databases"
    
    if args.debug:
        app_execution(save_location)
        exit(0)
    
    should_exit = False
    wallclock = clock()

    while not should_exit:
        if wallclock.has_enough_time_passed():
            app_execution(save_location)

def app_execution(save_location : Path):
    results = BBCWeatherFetcher().interpret()      
    database_handler = DatabaseHandlerEX1(
                folder=save_location, 
                database_name="weather_reports")
    database_handler.create(table_name = "reports_by_hour")
    database_handler.update(table_name = "reports_by_hour", data = asdict(results))

if __name__ == "__main__":
    run()