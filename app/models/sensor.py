from sqlalchemy import Column, String, Float, DateTime, Integer
from ..config.db import Base


class SensorMetric(Base):
    __tablename__ = "sensor_metrics"
    id = Column(Integer, primary_key=True, index=True)
    sensor_id = Column(String, index=True, nullable=False)
    reading = Column(Float, nullable=False)
    timestamp = Column(DateTime, nullable=False)
