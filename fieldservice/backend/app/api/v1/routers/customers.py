from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from uuid import UUID

from app import deps
from app.models.customer import Customer
from app.api.v1.schemas import customer as schemas

router = APIRouter()


@router.post("/", response_model=schemas.CustomerRead)
def create_customer(payload: schemas.CustomerCreate, db: Session = Depends(deps.get_db)):
    obj = Customer(**payload.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


@router.get("/", response_model=list[schemas.CustomerRead])
def list_customers(db: Session = Depends(deps.get_db)):
    return db.query(Customer).all()
