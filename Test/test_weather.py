import unittest
from services.weather_service import get_weather

class TestWeather(unittest.TestCase):

    def test_ciudad_valida(self):
        result = get_weather("Bogota")
        self.assertIn("temperature", result)

    def test_ciudad_invalida(self):
        result = get_weather("CiudadFake123")
        self.assertIn("error", result)