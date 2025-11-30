from sqlalchemy.orm import Session
from typing import List
from app.models.order import Order
from app.schemas.order import OrderCreate

class OrderService:
    @staticmethod
    def get_orders_by_customer(db: Session, customer_id: int, limit: int = 5) -> List[Order]:
        return db.query(Order).filter(Order.customer_id == customer_id).order_by(Order.order_date.desc()).limit(limit).all()
    
    @staticmethod
    def create_order(db: Session, order: OrderCreate) -> Order:
        db_order = Order(**order.dict())
        db.add(db_order)
        db.commit()
        db.refresh(db_order)
        return db_order
    
    @staticmethod
    def get_customer_recent_products(db: Session, customer_id: int, limit: int = 5) -> List[str]:
        orders = db.query(Order).filter(Order.customer_id == customer_id).order_by(Order.order_date.desc()).limit(limit).all()
        return [order.product_name for order in orders]