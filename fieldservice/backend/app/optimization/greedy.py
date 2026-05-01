from datetime import datetime, timedelta
from typing import List

from .plan_types import VisitData, TechnicianData, Plan, Route, Assignment
from .feasibility import check_hard_constraints


def greedy_seed(visits: List[VisitData], technicians: List[TechnicianData], lamb) -> Plan:
    plan = Plan()
    for tech in technicians:
        plan.routes[tech.id] = Route(technician_id=tech.id, assignments=[])
    for visit in visits:
        for tech in technicians:
            route = plan.routes[tech.id]
            if check_hard_constraints(route, visit, len(route.assignments), tech):
                start = visit.window_start
                end = start + timedelta(minutes=visit.duration_min)
                assign = Assignment(
                    visit_id=visit.id,
                    technician_id=tech.id,
                    start=start,
                    end=end,
                    route_seq=len(route.assignments),
                )
                route.assignments.append(assign)
                break
    return plan
