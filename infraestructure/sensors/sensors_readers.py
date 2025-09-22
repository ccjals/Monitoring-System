from domain.ports import SensorReader
from domain.entities import Sensor, Measure
from datetime import datetime, UTC
# Importar librerias para leer el sensor DHT22

class TempAndHumReader(SensorReader):
    def __init__(self, sensor: Sensor = Sensor("DHT22", "temperature and humidity", "°C and %HR")):
        self.sensor = sensor

    def read(self) -> list[Measure]:
        # Lógica real de lectura aquí
        temperature = 20.1
        humidity = 65.8

        timestamp = datetime.now(UTC)

        return [
            Measure(sensor_id=self.sensor.id, parameter="temperature", value=temperature, timestamp=timestamp),
            Measure(sensor_id=self.sensor.id, parameter="humidity", value=humidity, timestamp=timestamp),
        ]
    
class CO2Reader(SensorReader):
    def __init__(self, sensor: Sensor = Sensor("MH-Z19C", "co2", "ppm")):
        self.sensor = sensor

    def read(self) -> list[Measure]:
        value = 100.0
        timestamp = datetime.now(UTC)
        return [Measure(sensor_id=self.sensor.id, parameter="co2", value=value, timestamp=timestamp)]
    
class PMReader(SensorReader):
    def __init__(self, sensor: Sensor = Sensor("SDS011", "pm concentration", "ug/m3")):
        self.sensor = sensor

    def read(self) -> list[Measure]:
        pm25, pm10 = 525.0, 110.0
        timestamp = datetime.now(UTC)
        return [
            Measure(sensor_id=self.sensor.id, parameter="pm2.5", value=pm25, timestamp=timestamp),
            Measure(sensor_id=self.sensor.id, parameter="pm10", value=pm10, timestamp=timestamp),
        ]
    
class UVReader(SensorReader):
    def __init__(self, sensor: Sensor = Sensor("GUVA-S12SD", "uv", "mW/cm2")):
        self.sensor = sensor

    def read(self) -> list[Measure]:
        value = 12.0
        timestamp = datetime.now(UTC)
        return [Measure(sensor_id=self.sensor.id, parameter="uv", value=value, timestamp=timestamp)]