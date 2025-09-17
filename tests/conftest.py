import pytest
from fastapi.testclient import TestClient
from app.main import app


@pytest.fixture(scope="module")
def client() -> TestClient:
    """Create a test client for the FastAPI app"""
    with TestClient(app) as test_client:
        yield test_client
