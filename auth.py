from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
import models, schemas
from auth.auth import hash_pw, verify, create_token

router = APIRouter(prefix="/auth", tags=["Auth"])

def db():
    db=SessionLocal()
    try: yield db
    finally: db.close()

@router.post("/signup")
def signup(u:schemas.UserCreate, db:Session=Depends(db)):
    existing = db.query(models.User).filter_by(username=u.username).first()
    if existing: raise HTTPException(400,"User exists")
    user = models.User(username=u.username, hashed_password=hash_pw(u.password))
    db.add(user); db.commit(); db.refresh(user)
    return {"msg":"ok"}

@router.post("/login")
def login(u:schemas.UserCreate, db:Session=Depends(db)):
    user = db.query(models.User).filter_by(username=u.username).first()
    if not user or not verify(u.password, user.hashed_password):
        raise HTTPException(401,"Bad credentials")
    token = create_token({"sub":user.username})
    return {"access_token":token}