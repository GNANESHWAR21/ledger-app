from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
import models, schemas

router=APIRouter(prefix="/invoices", tags=["Invoices"])

def db():
    d=SessionLocal()
    try: yield d
    finally: d.close()

@router.post("/")
def create(i:schemas.InvoiceCreate, db:Session=Depends(db)):
    obj=models.Invoice(**i.dict()); db.add(obj); db.commit(); db.refresh(obj); return obj