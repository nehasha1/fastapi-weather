from sqlalchemy import Column, Integer, String, Float
from .database import Base

class WeatherCache(Base):
    __tablename__ = "weather_cache"

    id = Column(Integer, primary_key=True, index=True)
    city = Column(String, unique=True, index=True)
    temperature = Column(Float)
    description = Column(String)
    timestamp = Column(String)
