from fastapi import status, APIRouter, Depends, Request
from ..schemas.sensor import SensorIn
from sqlalchemy.orm import Session
from ..config.db import get_db
from ..services.sensor import ingest_reading
sensor_router = APIRouter(prefix="/api/sensor")

@sensor_router.post("/ingest",response_model = SensorIn)
async def get_readings(reading:SensorIn,db:Session = Depends(get_db)):
    return await ingest_reading(reading,db)