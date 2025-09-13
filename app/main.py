from fastapi import FastAPI
from . import weather_router

app = FastAPI(title="Weather API Wrapper", version="1.0.0")

# include weather routes
app.include_router(weather_router.router)
