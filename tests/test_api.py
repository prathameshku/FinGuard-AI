
from fastapi.testclient import TestClient

from finguard.api.main import app

# Create test client
client = TestClient(app)


# Test home endpoint
def test_home_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["message"] == "Welcome to FinGuard AI"
    assert response.json()["status"] == "Application is running"


# Test health endpoint
def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
    assert response.json()["project"] == "FinGuard AI"
    assert "timestamp" in response.json()
