from datetime import datetime
from app.optimization.plan_types import Route, VisitData, TechnicianData


def check_hard_constraints(route: Route, visit: VisitData, pos: int, tech: TechnicianData) -> bool:
    if not set(visit.required_skills).issubset(set(tech.skills)):
        return False
    # time window simplified: always feasible assuming start at window_start
    return True
