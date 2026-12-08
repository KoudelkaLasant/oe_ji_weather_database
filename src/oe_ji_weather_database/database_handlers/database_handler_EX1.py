from .database_handler import DatabaseHandler
from pathlib import Path
import sqlite3
from typing import Dict, Any

class DatabaseHandlerEX1(DatabaseHandler):
    def __init__(self, folder: Path, database_name : str):
        self.folder = folder
        self.database_name = database_name
        self.database_full_path = self.folder / (self.database_name + ".sqlite3")
    def create(self, table_name : str):
        instruction = f"""CREATE TABLE IF NOT EXISTS {table_name}"""
        instruction += "("
        for entry in self.get_spec():
            instruction += "\n" + entry
            instruction += ","
        instruction = instruction[:-2] + "))"
        with sqlite3.connect(self.database_full_path) as connection:
            connection.execute(instruction)
    def update(self, table_name : str, data :  Dict[Any]):
        instruction = f"""INSERT INTO {table_name} ("""
        for key in data.keys():
            instruction += key + ",\n"
        instruction = instruction[:-2] + ")\nVALUES ("""
        for key in data.keys():
            instruction += ":" + key + ",\n"
        instruction = instruction[:-2] + ")"
        with sqlite3.connect(self.database_full_path) as connection:
            connection.execute(instruction, data)
    def get_spec(self):
        # TODO: currently a duplication of schema established in FinalWeatherReport?
        return [
            "temperature_centigrade REAL NOT NULL",
            "wind_speed_mph REAL NOT NULL",
            "wind_direction TEXT NOT NULL",
            "humidity_percentage REAL NOT NULL",
            "pressure_mb REAL NOT NULL",
            "visibility TEXT NOT NULL",
            "epoch_time_utc INTEGER NOT NULL",
            "readable_timestamp TEXT NOT NULL",
            "PRIMARY KEY (epoch_time_utc)",
        ]