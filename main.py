from infraestructure.sensors.sensors_readers import TempAndHumReader, CO2Reader, PMReader, UVReader
from infraestructure.influx.measure_repository import InfluxMeasureRepository
from application.sensor_orchestrator import SensorOrchestrator

sensor_1 = TempAndHumReader()
sensor_2 = CO2Reader()
sensor_3 = PMReader()
sensor_4 = UVReader()

orquestador = SensorOrchestrator(
    sensors=[sensor_1, sensor_2, sensor_3, sensor_4],
    repository=InfluxMeasureRepository()
)

orquestador.read_and_publish_all()
