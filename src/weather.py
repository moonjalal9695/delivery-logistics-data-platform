import logging
import requests

logger = logging.getLogger(__name__)
URL = "https://api.open-meteo.com/v1/forecast"


def fetch_current_weather(lat: float, lon: float) -> dict:
    params = {
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m,precipitation,wind_speed_10m",
    }
    response = requests.get(URL, params=params, timeout=10)
    response.raise_for_status()
    logger.info("Weather fetched for %s,%s", lat, lon)
    return response.json()["current"]


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    print(fetch_current_weather(23.81, 90.41))  # ঢাকা