from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
import models, schemas

router=APIRouter(prefix="/payments", tags=["Payments"])

def db():
    d=SessionLocal()
    try: yield d
    finally: d.close()

@router.post("/")
def create(p:schemas.PaymentCreate, db:Session=Depends(db)):
    obj=models.Payment(**p.dict()); db.add(obj); db.commit(); db.refresh(obj); return obj