import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from services.weather_service import get_weather

def main():
    city = input("Ingresa una ciudad: ")
    result = get_weather(city)

    if "error" in result:
        print("❌ Error:", result["error"])
    else:
        print(f"\n🌤 Clima en {result['city']}:")
        print(f"Temperatura: {result['temperature']}°C")
        print(f"Viento: {result['windspeed']} km/h")

if __name__ == "__main__":
    main()