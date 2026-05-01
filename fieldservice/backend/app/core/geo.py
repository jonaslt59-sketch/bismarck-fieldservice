import math
import requests


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    R = 6371
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)
    a = math.sin(dphi/2)**2 + math.cos(phi1)*math.cos(phi2)*math.sin(dlambda/2)**2
    return 2 * R * math.atan2(math.sqrt(a), math.sqrt(1 - a))


def osrm_route_time_minutes(lat1: float, lon1: float, lat2: float, lon2: float, osrm_url: str) -> float | None:
    try:
        url = f"{osrm_url}/route/v1/driving/{lon1},{lat1};{lon2},{lat2}?overview=false"
        r = requests.get(url, timeout=2)
        r.raise_for_status()
        seconds = r.json()["routes"][0]["duration"]
        return seconds / 60.0
    except Exception:
        return None
