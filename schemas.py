from pydantic import BaseModel
from datetime import date

class UserCreate(BaseModel):
    username: str
    password: str

class User(BaseModel):
    id: int
    username: str
    class Config: orm_mode = True

class CustomerCreate(BaseModel):
    name:str
    phone:str|None=None
    opening_balance:float=0

class InvoiceCreate(BaseModel):
    customer_id:int
    amount:float
    date:date

class PaymentCreate(BaseModel):
    customer_id:int
    amount:float
    date:date