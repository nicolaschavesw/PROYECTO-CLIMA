import requests
from config import GEOCODING_URL, WEATHER_URL
def get_coordinates(city):
    try:
        response = requests.get(GEOCODING_URL, params={"name": city, "count": 1})
        response.raise_for_status()
        data = response.json()

        if "results" not in data or len(data["results"]) == 0:
            raise ValueError(f"No se encontró la ciudad: {city}")

        result = data["results"][0]
        return result["latitude"], result["longitude"], result["name"]

    except requests.exceptions.RequestException as e:
        raise ConnectionError(f"Error al conectar con la API de geocodificación: {e}")


from utils.cache import get_cached_weather, set_cached_weather

def get_weather(city: str) -> dict:
    cached = get_cached_weather(city)
    if cached:
        print("⚡ Usando datos en caché")
        return cached

    try:
        lat, lon, city_name = get_coordinates(city.strip())

        response = requests.get(
            WEATHER_URL,
            params={
                "latitude": lat,
                "longitude": lon,
                "current_weather": True
            },
            timeout=5
        )

        response.raise_for_status()
        data = response.json()

        weather = data.get("current_weather")
        if not weather:
            return {"error": "Datos del clima no disponibles"}

        result = {
            "city": city_name,
            "temperature": weather.get("temperature"),
            "windspeed": weather.get("windspeed"),
            "weathercode": weather.get("weathercode")
        }

        set_cached_weather(city, result)

        return result

    except Exception as e:
        return {"error": str(e)}