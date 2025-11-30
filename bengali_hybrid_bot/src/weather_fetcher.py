import requests

HEADERS = {"User-Agent": "BengaliHybridBot/1.0 (+you@example.com)"}

def geocode_city(city_name, timeout=8):
    try:
        url = "https://nominatim.openstreetmap.org/search"
        params = {"q": city_name, "format": "json", "limit": 1}
        r = requests.get(url, params=params, headers=HEADERS, timeout=timeout)
        arr = r.json()
        if arr:
            return float(arr[0]["lat"]), float(arr[0]["lon"])
    except Exception:
        return None

def fetch_current_weather(lat, lon, timeout=8):
    try:
        url = "https://api.open-meteo.com/v1/forecast"
        params = {
            "latitude": lat,
            "longitude": lon,
            "current_weather": True,
            "timezone": "Asia/Dhaka"
        }
        r = requests.get(url, params=params, headers=HEADERS, timeout=timeout)
        return r.json().get("current_weather")
    except Exception:
        return None
