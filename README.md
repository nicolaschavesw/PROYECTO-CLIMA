PROYECTO CLIMA - Python

Aplicación de consola en Python que permite obtener el clima actual de una ciudad ingresada por el usuario, utilizando la API de Open-Meteo.


-----Estructura del proyecto-----

PROYECTO CLIMA/
│
├── Models/
│   └── weather_model.py
│
├── services/
│   └── weather_service.py
│
├── tests/
│   └── test_weather.py
│
├── utils/
│   ├── cache.py
│   └── formatter.py
│
├── config.py
├── main.py
├── requirements.txt
└── README.md


-----Requisitos-----

Python 3.10 o superior
pip

-----Instalación-----

1. Clonar el repositorio:
git clone https://github.com/tu-usuario/weather-app.git
cd weather-app

2. Crear entorno virtual:
python -m venv venv

3. Activar entorno virtual:

Windows:

venv\Scripts\activate

Linux / Mac:

source venv/bin/activate

4. Instalar dependencias:
pip install -r requirements.txt


-----Uso-----

Ejecuta la aplicación:

python main.py

Luego ingresa una ciudad:

Ingresa una ciudad: Bogota

Salida esperada:

🌤 Clima en Bogotá:
Temperatura: 18°C
Viento: 5 km/h

-----Pruebas-----

Para ejecutar los tests:

python -m unittest discover

-----APIs utilizadas-----

Geocoding API

Convierte el nombre de la ciudad en coordenadas.

https://geocoding-api.open-meteo.com/v1/search?name=Ciudad

Weather API

Obtiene el clima usando latitud y longitud.

https://api.open-meteo.com/v1/forecast?latitude=...&longitude=...&current_weather=true

-----Manejo de errores-----

La aplicación controla:

-Ciudad no encontrada
-Entrada vacía o inválida
-Fallos de conexión con la API
-Respuestas incompletas

-----Mejoras futuras-----

-Interfaz gráfica (Tkinter o web)
-Soporte multilenguaje
-Pronóstico extendido
-Detección automática de ubicación
-Despliegue como API (FastAPI)

-----Autor-----

Desarrollado por Nicolás Chaves

-----Licencia-----

Este proyecto es de uso libre para aprendizaje y mejora personal.