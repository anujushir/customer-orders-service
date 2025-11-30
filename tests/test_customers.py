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

# Create tables
Base.metadata.create_all(bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)

def test_create_customer():
    response = client.post(
        "/customers/",
        json={
            "email": "test@example.com",
            "first_name": "John",
            "last_name": "Doe",
            "phone": "1234567890",
            "address": "123 Main St"
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "test@example.com"
    assert data["first_name"] == "John"
    assert "id" in data

def test_get_customer():
    # First create a customer
    create_response = client.post(
        "/customers/",
        json={
            "email": "get_test@example.com",
            "first_name": "Jane",
            "last_name": "Smith"
        }
    )
    customer_id = create_response.json()["id"]
    
    # Then retrieve them
    response = client.get(f"/customers/{customer_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == customer_id
    assert data["email"] == "get_test@example.com"

def test_get_nonexistent_customer():
    response = client.get("/customers/9999")
    assert response.status_code == 404

def test_get_customers():
    response = client.get("/customers/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)