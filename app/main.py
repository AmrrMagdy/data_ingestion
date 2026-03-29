from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers.sensor import sensor_router
from app.core.exceptions import RequestValidationError, validation_exception_handler

app = FastAPI()
app.add_exception_handler(RequestValidationError, validation_exception_handler)


"""CORS middleware incase browser interaction needed"""
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

app.include_router(sensor_router)
