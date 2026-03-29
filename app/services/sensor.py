from fastapi import HTTPException, status, Depends, Request
from ..models.sensor import SensorMetric
import logging

logger = logging.getLogger("sensor_service")


async def ingest_reading(payload, db):
    try:
        new_reading = SensorMetric(
            sensor_id=payload.sensor_id,
            reading=payload.reading,
            timestamp=payload.timestamp,
        )
        db.add(new_reading)
        db.commit()
        db.refresh(new_reading)

        return new_reading
    except Exception as e:
        db.rollback()
        logger.error(f"Technical Error: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An internal server error occurred.",
        )
