from domain.entities import Measure
from domain.ports import MeasureRepository
from influxdb_client import InfluxDBClient, Point, WritePrecision
from infraestructure.config import Config

class InfluxMeasureRepository(MeasureRepository):
    
    def __init__(self):
        self.config = Config.load()
    
    def save(self, measure: Measure) -> None:
        self.client = InfluxDBClient(
            url=self.config.influx_url,
            token=self.config.influx_api_token,
            org=self.config.org
        )
        self.write_api = self.client.write_api()
        self.bucket = self.config.bucket
        self.org = self.config.org
        point = (
            Point("environment")  # measurement genérico
            .tag("sensor_id", measure.sensor_id)
            .tag("parameter", measure.parameter)  # ahora queda claro qué mide
            .field("value", float(measure.value))
            .time(measure.timestamp, WritePrecision.NS)
        )
        self.write_api.write(bucket=self.bucket, org=self.org, record=point)
        self.write_api.flush()
        self.write_api.close()
        self.client.close()