from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Dict
from uuid import UUID


@dataclass
class VisitData:
    id: UUID
    site_lat: float
    site_lon: float
    duration_min: int
    window_start: datetime
    window_end: datetime
    required_skills: List[str]


@dataclass
class TechnicianData:
    id: UUID
    home_lat: float
    home_lon: float
    skills: List[str]


@dataclass
class Assignment:
    visit_id: UUID
    technician_id: UUID
    start: datetime
    end: datetime
    route_seq: int


@dataclass
class Route:
    technician_id: UUID
    assignments: List[Assignment] = field(default_factory=list)


@dataclass
class Plan:
    routes: Dict[UUID, Route] = field(default_factory=dict)
