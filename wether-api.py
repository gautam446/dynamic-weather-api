from fastapi import FastAPI
from pydantic import BaseModel
import requests

app = FastAPI()

API_KEY = "YOUR_API_KEY"


class Weather(BaseModel):
    city: str


@app.post("/weather")
def get_weather(data: Weather):

    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={data.city}"
        f"&appid={API_KEY}"
        f"&units=metric"
    )

    response = requests.get(url)

    weather_data = response.json()

    return {
        "city": weather_data["name"],
        "temperature": weather_data["main"]["temp"],
        "humidity": weather_data["main"]["humidity"],
        "description": weather_data["weather"][0]["description"]
    }