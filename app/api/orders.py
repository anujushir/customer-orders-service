from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.models.database import get_db
from app.schemas.order import Order, OrderCreate
from app.services.order_service import OrderService
from app.services.customer_service import CustomerService

router = APIRouter(prefix="/orders", tags=["orders"])

@router.post("/", response_model=Order, status_code=status.HTTP_201_CREATED)
def create_order(order: OrderCreate, db: Session = Depends(get_db)):
    # Verify customer exists
    customer = CustomerService.get_customer(db, order.customer_id)
    if not customer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Customer not found"
        )
    
    return OrderService.create_order(db, order)

@router.get("/customer/{customer_id}", response_model=List[Order])
def get_customer_orders(customer_id: int, db: Session = Depends(get_db)):
    customer = CustomerService.get_customer(db, customer_id)
    if not customer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Customer not found"
        )
    
    return OrderService.get_orders_by_customer(db, customer_id)