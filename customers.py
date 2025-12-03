from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
import models, schemas

router = APIRouter(prefix="/customers", tags=["Customers"])

def db():
    d=SessionLocal()
    try: yield d
    finally: d.close()

@router.post("/")
def create_customer(c:schemas.CustomerCreate, db:Session=Depends(db)):
    obj=models.Customer(**c.dict()); db.add(obj); db.commit(); db.refresh(obj); return obj

@router.get("/")
def list(db:Session=Depends(db)): return db.query(models.Customer).all()