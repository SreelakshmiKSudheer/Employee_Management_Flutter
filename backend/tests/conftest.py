import pytest
from fastapi.testclient import TestClient
from app.main import app

@pytest.fixture
def client():
    """Fixture for test client"""
    return TestClient(app)

@pytest.fixture
def test_employee_data():
    """Fixture for test employee data"""
    return {
        "first_name": "John",
        "last_name": "Doe",
        "email": "john@example.com",
        "phone": "1234567890",
        "department_id": "test_dept",
        "position": "Software Engineer",
        "hire_date": "2023-01-01T00:00:00",
        "salary": 50000.0,
        "status": "active"
    }

@pytest.fixture
def test_department_data():
    """Fixture for test department data"""
    return {
        "name": "Engineering",
        "description": "Engineering Department",
        "manager_id": None
    }
