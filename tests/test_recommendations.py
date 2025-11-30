import pytest
from fastapi.testclient import TestClient
import asyncio

client = TestClient(app)

def test_get_recommendations():
    # Create customer and orders first
    customer_response = client.post(
        "/customers/",
        json={
            "email": "rec_test@example.com",
            "first_name": "Recommendation",
            "last_name": "User"
        }
    )
    customer_id = customer_response.json()["id"]
    
    # Add some orders
    client.post(
        "/orders/",
        json={
            "customer_id": customer_id,
            "product_name": "Smartphone",
            "quantity": 1,
            "price": 699.99
        }
    )
    
    # Get recommendations
    response = client.get(f"/recommendations/customer/{customer_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["customer_id"] == customer_id
    assert "recommendations" in data
    assert "rationale" in data

def test_get_recommendations_no_customer():
    response = client.get("/recommendations/customer/9999")
    assert response.status_code == 404

def test_get_recommendations_no_orders():
    # Create customer with no orders
    customer_response = client.post(
        "/customers/",
        json={
            "email": "no_orders@example.com",
            "first_name": "No",
            "last_name": "Orders"
        }
    )
    customer_id = customer_response.json()["id"]
    
    response = client.get(f"/recommendations/customer/{customer_id}")
    assert response.status_code == 400