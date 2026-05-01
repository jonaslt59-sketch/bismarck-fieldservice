import uuid
from sqlalchemy import Column, String, JSON, DateTime
from datetime import datetime

from .base import Base


class PlanScenario(Base):
    __tablename__ = "plan_scenarios"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String)
    assignment_json = Column(JSON)
    objective_values = Column(JSON)
    explanation_json = Column(JSON)
    created_at = Column(DateTime, default=datetime.utcnow)
