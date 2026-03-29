import logging
from fastapi import Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse


def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler("error_log.log"),  
        ],
    )
    return logging.getLogger("sensor_service")


logger = setup_logging()


async def validation_exception_handler(request: Request, exc: RequestValidationError):
    logger.warning(
        f"VALIDATION_FAILED | Path: {request.url.path} | Errors: {exc.errors()}"
    )
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "status": "error",
            "message": "The missing required fields.",
            "code": "VALIDATION_ERROR",
        },
    )
