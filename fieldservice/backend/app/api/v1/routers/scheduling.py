from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from uuid import UUID

from app import deps
from app.models.visit import Visit
from app.models.technician import Technician
from app.api.v1.schemas import scheduling as schemas
from app.optimization.plan_types import VisitData, TechnicianData
from app.optimization import greedy, local_search, cost, explain

router = APIRouter()


def _load_visits(db: Session, ids: list[UUID] | None) -> list[Visit]:
    q = db.query(Visit)
    if ids:
        q = q.filter(Visit.id.in_(ids))
    return q.all()


def _load_techs(db: Session, ids: list[UUID] | None) -> list[Technician]:
    q = db.query(Technician)
    if ids:
        q = q.filter(Technician.id.in_(ids))
    return q.all()


@router.post("/plan", response_model=schemas.PlanResponse)
def plan(req: schemas.PlanRequest, db: Session = Depends(deps.get_db)):
    visits = _load_visits(db, req.visit_ids)
    techs = _load_techs(db, req.technician_ids)
    visits_data = [
        VisitData(
            id=v.id,
            site_lat=v.site.lat,
            site_lon=v.site.lon,
            duration_min=v.duration_min,
            window_start=v.window_start,
            window_end=v.window_end,
            required_skills=v.required_skills,
        )
        for v in visits
    ]
    techs_data = [
        TechnicianData(id=t.id, home_lat=t.home_lat, home_lon=t.home_lon, skills=t.skills)
        for t in techs
    ]

    profiles = {
        "min_km": cost.LambdaWeights(contrib=0.8),
        "max_on_time": cost.LambdaWeights(win_viol=2.0, overtime=1.2),
        "min_cost": cost.LambdaWeights(overtime=1.5, reshuffle=0.7, contrib=1.2),
    }

    scenarios = []
    for name, lamb in profiles.items():
        plan_obj = greedy.greedy_seed(visits_data, techs_data, lamb)
        plan_obj = local_search.local_search(plan_obj, lamb)
        metrics = cost.cost_components(plan_obj, lamb)
        assignments = []
        for route in plan_obj.routes.values():
            assignments.extend(route.assignments)
        assignment_models = [
            schemas.Assignment(
                visit_id=a.visit_id,
                technician_id=a.technician_id,
                start=a.start,
                end=a.end,
                route_seq=a.route_seq,
            )
            for a in assignments
        ]
        explanations = explain.explain_assignment(plan_obj, lamb)
        scenarios.append(
            schemas.Scenario(
                name=name,
                objective_values=metrics,
                assignment=assignment_models,
                explanation=explanations,
            )
        )
    return schemas.PlanResponse(scenarios=scenarios)
