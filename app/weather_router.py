from fastapi import APIRouter, HTTPException
from .database import SessionLocal
from .models import WeatherCache
from .schemas import WeatherResponse
import requests, os
from datetime import datetime, timedelta

router = APIRouter()

API_KEY = os.getenv("OPENWEATHER_API_KEY", "your_api_key_here")
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

@router.get("/weather/{city}", response_model=WeatherResponse)
def get_weather(city: str):
    db = SessionLocal()
    cache = db.query(WeatherCache).filter_by(city=city).first()

    # return cached result if not older than 10 minutes
    if cache and datetime.fromisoformat(cache.timestamp) > datetime.utcnow() - timedelta(minutes=10):
        return WeatherResponse(
            city=cache.city,
            temperature=cache.temperature,
            weather=cache.description,
            cached=True
        )

    # fetch from OpenWeather API
    params = {"q": city, "appid": API_KEY, "units": "metric"}
    response = requests.get(BASE_URL, params=params)

    if response.status_code != 200:
        raise HTTPException(status_code=404, detail="City not found")

    data = response.json()
    weather_info = WeatherResponse(
        city=data["name"],
        temperature=data["main"]["temp"],
        weather=data["weather"][0]["description"],
        cached=False
    )

    # save/update cache
    if cache:
        cache.temperature = weather_info.temperature
        cache.description = weather_info.weather
        cache.timestamp = datetime.utcnow().isoformat()
    else:
        db.add(WeatherCache(
            city=weather_info.city,
            temperature=weather_info.temperature,
            description=weather_info.weather,
            timestamp=datetime.utcnow().isoformat()
        ))

    db.commit()
    return weather_info
