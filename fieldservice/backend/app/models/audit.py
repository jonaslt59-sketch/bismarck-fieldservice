import uuid
from sqlalchemy import Column, String, JSON, DateTime
from datetime import datetime

from .base import Base


class AuditEvent(Base):
    __tablename__ = "audit_events"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    action = Column(String)
    payload = Column(JSON)
    created_at = Column(DateTime, default=datetime.utcnow)
