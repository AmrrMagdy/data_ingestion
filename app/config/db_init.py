from ..config.db import Base, engine
from ..models.sensor import SensorMetric
print("Creating database tables...")
Base.metadata.create_all(engine)
print("Database tables created successfully.")