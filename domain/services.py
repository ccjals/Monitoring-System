from domain.entities import Measure

def validate_measurement(measure: Measure) -> bool:
    if measure.parameter == "temperature":
        return -40.0 <= measure.value <= 125.0
    elif measure.parameter == "humidity":
        return 0.0 <= measure.value <= 100.0
    elif measure.parameter == "co2":
        return 0.0 <= measure.value <= 5000.0
    elif measure.parameter == "pm2.5":
        return 0.0 <= measure.value <= 1000.0
    elif measure.parameter == "pm10":
        return 0.0 <= measure.value <= 1000.0
    elif measure.parameter == "uv":
        return 0.0 <= measure.value <= 15.0
    return False
