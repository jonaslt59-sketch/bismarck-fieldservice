from pydantic import BaseModel
from typing import List, Dict, Any
from uuid import UUID
from datetime import datetime


class LambdaWeights(BaseModel):
    win_viol: float = 1.0
    overtime: float = 1.0
    reshuffle: float = 0.5
    contrib: float = 1.0


class PlanRequest(BaseModel):
    lambda_: LambdaWeights | None = None
    visit_ids: List[UUID] | None = None
    technician_ids: List[UUID] | None = None


class Assignment(BaseModel):
    visit_id: UUID
    technician_id: UUID
    start: datetime
    end: datetime
    route_seq: int


class Scenario(BaseModel):
    name: str
    objective_values: Dict[str, float]
    assignment: List[Assignment]
    explanation: List[Dict[str, Any]]


class PlanResponse(BaseModel):
    scenarios: List[Scenario]
