from fastapi import FastAPI
from database import Base, engine
import models
from routes import customers, invoices, payments
from routes import auth as auth_routes

Base.metadata.create_all(engine)
app = FastAPI()

app.include_router(auth_routes.router)
app.include_router(customers.router)
app.include_router(invoices.router)
app.include_router(payments.router)