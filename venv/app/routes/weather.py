from fastapi import APIRouter
from app.services.weather_services import get_weather

router = APIRouter(prefix="/weather", tags=["Weather"])

@router.get("/{city}")
def fetch_weather(city: str):
    return get_weather(city)
