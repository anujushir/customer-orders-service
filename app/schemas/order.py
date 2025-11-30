from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class OrderBase(BaseModel):
    product_name: str
    quantity: int
    price: float

class OrderCreate(OrderBase):
    customer_id: int

class Order(OrderBase):
    id: int
    customer_id: int
    order_date: datetime
    
    class Config:
        from_attributes = True