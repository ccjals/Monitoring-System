from dataclasses import dataclass
from datetime import datetime

@dataclass
class Sensor:
    id: str
    parameters: str
    units: str

@dataclass
class Measure:
    sensor_id: str
    parameter: str
    value: float
    timestamp: datetime