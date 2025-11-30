import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.models.database import Base, get_db

# Create test database
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)

def test_create_order():
    # First create a customer
    customer_response = client.post(
        "/customers/",
        json={
            "email": "order_test@example.com",
            "first_name": "Order",
            "last_name": "User"
        }
    )
    customer_id = customer_response.json()["id"]
    
    # Then create an order
    response = client.post(
        "/orders/",
        json={
            "customer_id": customer_id,
            "product_name": "Test Product",
            "quantity": 2,
            "price": 29.99
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["product_name"] == "Test Product"
    assert data["customer_id"] == customer_id

def test_create_order_invalid_customer():
    response = client.post(
        "/orders/",
        json={
            "customer_id": 9999,
            "product_name": "Test Product",
            "quantity": 1,
            "price": 19.99
        }
    )
    assert response.status_code == 404

def test_get_customer_orders():
    # Create customer and order first
    customer_response = client.post(
        "/customers/",
        json={
            "email": "orders_test@example.com",
            "first_name": "Orders",
            "last_name": "Test"
        }
    )
    customer_id = customer_response.json()["id"]
    
    # Create an order
    client.post(
        "/orders/",
        json={
            "customer_id": customer_id,
            "product_name": "Test Product",
            "quantity": 1,
            "price": 19.99
        }
    )
    
    # Get customer orders
    response = client.get(f"/orders/customer/{customer_id}")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0