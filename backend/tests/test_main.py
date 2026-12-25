import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()

def test_unauthorized_profile():
    # Attempting to fetch current profile without token
    response = client.get("/api/v1/auth/me")
    assert response.status_code == 401
