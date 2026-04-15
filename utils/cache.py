import json
import os
import time

CACHE_FILE = "weather_cache.json"
from config import CACHE_DURATION

def load_cache():
    if not os.path.exists(CACHE_FILE):
        return {}

    try:
        with open(CACHE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return {}


def save_cache(cache):
    with open(CACHE_FILE, "w", encoding="utf-8") as f:
        json.dump(cache, f, indent=4)


def get_cached_weather(city):
    cache = load_cache()
    city_key = city.lower()

    if city_key in cache:
        entry = cache[city_key]
        timestamp = entry["timestamp"]

        if time.time() - timestamp < CACHE_DURATION:
            return entry["data"]

    return None


def set_cached_weather(city, data):
    cache = load_cache()
    city_key = city.lower()

    cache[city_key] = {
        "timestamp": time.time(),
        "data": data
    }

    save_cache(cache)