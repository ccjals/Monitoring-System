import os
from dotenv import load_dotenv

class Config:
    """Clase de configuración centralizada para la aplicación."""

    def __init__(self):
        load_dotenv()
        self.influx_url = os.getenv("INFLUX_URL")
        self.influx_api_token = os.getenv("INFLUX_API_TOKEN")
        self.org = "ccjals"
        self.bucket = "_monitoring"

    @classmethod
    def load(cls):
        """Método de clase que devuelve una instancia de configuración."""
        return cls()