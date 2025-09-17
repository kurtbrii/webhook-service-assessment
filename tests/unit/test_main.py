import pytest
from fastapi.testclient import TestClient
from app.main import app


def test_app_initialization():
    """Test that the FastAPI app initializes correctly"""
    assert app.title == "Webhook Service"
    assert app.version == "1.0.0"
    assert app.docs_url == "/docs"
    assert app.redoc_url == "/redoc"


def test_root_endpoint(client: TestClient):
    """Test the root endpoint returns expected response"""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Webhook Service is running"}


def test_health_check_endpoint(client: TestClient):
    """Test the health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_cors_middleware(client: TestClient):
    """Test that CORS middleware is properly configured"""
    headers = {"Origin": "http://localhost:3000"}
    response = client.get("/", headers=headers)
    assert response.status_code == 200
    assert "access-control-allow-origin" in response.headers
