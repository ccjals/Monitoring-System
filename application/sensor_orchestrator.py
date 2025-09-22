from domain.ports import SensorReader, MeasureRepository
from domain.services import validate_measurement

class SensorOrchestrator:
    
    def __init__(self, sensors: list[SensorReader], repository: MeasureRepository):
        self.sensors = sensors
        self.repository = repository

    def read_and_publish_all(self):
        for sensor_reader in self.sensors:
            for measure in sensor_reader.read():
                if validate_measurement(measure):
                    print("Publicando: ", measure)
                    self.repository.save(measure)