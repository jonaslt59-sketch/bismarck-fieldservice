from dataclasses import dataclass
from datetime import datetime
from typing import Tuple, Dict
from uuid import UUID

from app.core.geo import haversine_km, osrm_route_time_minutes
from app.config import get_settings

settings = get_settings()


@dataclass
class LambdaWeights:
    win_viol: float = 1.0
    overtime: float = 1.0
    reshuffle: float = 0.5
    contrib: float = 1.0


def travel_time_minutes(p1: tuple[float, float], p2: tuple[float, float]) -> float:
    if settings.osrm_url:
        t = osrm_route_time_minutes(p1[0], p1[1], p2[0], p2[1], settings.osrm_url)
        if t is not None:
            return t
    km = haversine_km(p1[0], p1[1], p2[0], p2[1])
    return km * 1.6


def cost_components(plan, lamb: LambdaWeights) -> Dict[str, float]:
    return {"km": 0.0, "on_time_rate": 1.0, "overtime_min": 0.0, "cost_cents": 0.0, "contrib_margin_cents": 0.0}


def delta_cost_for_insertion(route, visit, pos: int, lamb: LambdaWeights) -> Tuple[float, Dict[str, float]]:
    return 0.0, {"travel": 0.0, "win_viol": 0.0, "overtime": 0.0, "reshuffle": 0.0, "contrib_margin": 0.0}
