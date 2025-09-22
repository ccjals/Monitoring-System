from abc import ABC, abstractmethod
from domain.entities import  Sensor, Measure
from typing import List

class SensorReader(ABC):
    @abstractmethod
    def read(self) -> List[Measure]:
        """Lee un sensor y devuelve una lista de mediciones."""
        pass

class MeasureRepository(ABC):
    @abstractmethod
    def save(self, measure: Measure) -> None:
        """Guarda una medición en algún medio (InfluxDB, Postgres, archivo, etc.)"""
        pass
