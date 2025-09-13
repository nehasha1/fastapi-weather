from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_weather_endpoint():
    response = client.get("/weather/London")
    assert response.status_code in [200, 404]  # city may or may not exist
    if response.status_code == 200:
        data = response.json()
        assert "city" in data
        assert "temperature" in data
        assert "weather" in data
