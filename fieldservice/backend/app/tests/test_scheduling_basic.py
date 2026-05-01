from datetime import datetime, timedelta
from fastapi.testclient import TestClient

from app.main import app
from app.db import Base, engine, SessionLocal
from app.models import technician, customer, site, visit


def setup_module(module):
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    c = customer.Customer(name="C1")
    db.add(c)
    db.flush()
    s = site.Site(customer_id=c.id, address="A", lat=52.52, lon=13.405)
    db.add(s)
    db.flush()
    for i in range(5):
        t = technician.Technician(name=f"T{i}", skills=["shk"], home_lat=52.52, home_lon=13.405)
        db.add(t)
    db.flush()
    for i in range(10):
        start = datetime(2020, 1, 1, 8, 0) + timedelta(minutes=30 * i)
        end = start + timedelta(minutes=60)
        v = visit.Visit(site_id=s.id, required_skills=["shk"], duration_min=60, window_start=start, window_end=end)
        db.add(v)
    db.commit()
    db.close()


def test_scheduling_basic():
    client = TestClient(app)
    r = client.post("/scheduling/plan", json={})
    assert r.status_code == 200
    data = r.json()
    assert len(data["scenarios"]) == 3
    db = SessionLocal()
    for scen in data["scenarios"]:
        assert scen["assignment"]
        for ass in scen["assignment"]:
            v = db.get(visit.Visit, ass["visit_id"])
            t = db.get(technician.Technician, ass["technician_id"])
            assert set(v.required_skills).issubset(set(t.skills))
            start = datetime.fromisoformat(ass["start"])
            assert v.window_start <= start <= v.window_end
    db.close()
