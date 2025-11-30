import pytest
from fastapi.testclient import TestClient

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