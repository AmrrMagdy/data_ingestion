from pydantic import BaseModel
from datetime import datetime


class SensorIn(BaseModel):
    sensor_id: str
    reading: float
    timestamp: datetime

    class Config:
        from_attributes = True
