import random
from datetime import datetime, timedelta

from sqlalchemy.orm import Session

from .db import engine, Base, SessionLocal
from .models import customer, site, technician, visit


def seed():
    Base.metadata.create_all(bind=engine)
    db: Session = SessionLocal()
    if db.query(technician.Technician).first():
        db.close()
        return
    customers = []
    for i in range(20):
        c = customer.Customer(name=f"Cust {i}")
        db.add(c)
        db.flush()
        s = site.Site(customer_id=c.id, address=f"Addr {i}", lat=52.52 + random.random()/100, lon=13.405 + random.random()/100)
        db.add(s)
        customers.append((c, s))
    techs = []
    skills_opts = [["shk"], ["elektro:l2"]]
    for i in range(10):
        skill = random.choice(skills_opts)
        t = technician.Technician(name=f"Tech {i}", skills=skill, home_lat=52.52, home_lon=13.405)
        db.add(t)
        techs.append(t)
    db.commit()
    for i in range(40):
        c, s = random.choice(customers)
        skill = random.choice(skills_opts)
        start = datetime.now().replace(hour=8, minute=0, second=0, microsecond=0) + timedelta(minutes=random.randint(0, 480))
        end = start + timedelta(minutes=random.choice([45,60,90,120]))
        v = visit.Visit(site_id=s.id, required_skills=skill, duration_min=random.choice([45,60,90,120]), window_start=start, window_end=end)
        db.add(v)
    db.commit()
    db.close()


if __name__ == "__main__":
    seed()
