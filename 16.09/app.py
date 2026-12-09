from datetime import datetime
import requests
from flask import Flask, render_template, request

app = Flask(__name__)


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/weather")
def weather():
    name = request.form.get("city", "").strip()
    if not name:
        return render_template("index.html", error="Введите название города.")
    try:
        response = requests.get("https://geocoding-api.open-meteo.com/v1/search",
                                params={"name": name, "language": "ru", "count": 1}, timeout=8)
        response.raise_for_status()
        cities = response.json().get("results", [])
        if not cities:
            return render_template("index.html", error="Город не найден.", city=name)
        city = cities[0]
        response = requests.get("https://api.open-meteo.com/v1/forecast", params={
            "latitude": city["latitude"], "longitude": city["longitude"],
            "current": "temperature_2m,wind_speed_10m,relative_humidity_2m"
        }, timeout=8)
        response.raise_for_status()
        current = response.json()["current"]
    except (requests.RequestException, KeyError, ValueError):
        return render_template("index.html", error="Сервис погоды недоступен.", city=name)
    return render_template("result.html", city=city, current=current,
                           time=datetime.now().strftime("%d.%m.%Y %H:%M"))


if __name__ == "__main__":
    app.run()
