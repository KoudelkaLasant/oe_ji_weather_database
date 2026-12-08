from abc import ABC, abstractmethod
from pathlib import Path
from typing import List

class DatabaseHandler(ABC):
    @abstractmethod
    def __init__(self, folder : Path, database_name : str):
        """Set up handler with initial values for finding / creating local sqlite file."""
        return
    @abstractmethod
    def create(self, table_name: str) -> None:
        """Create the database if it does not exist at the specified location."""
        pass
    @abstractmethod
    def get_spec(self) -> List[str]:
        """Return what the fields and tables should be."""
        pass