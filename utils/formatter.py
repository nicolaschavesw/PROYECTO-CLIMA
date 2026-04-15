def format_weather(data):
    current = data.get("current_weather", {})
    
    return f"""
🌤 Clima actual:
Temperatura: {current.get('temperature')}°C
Viento: {current.get('windspeed')} km/h
"""