from fastapi.testclient import TestClient

from app.main import app


def test_database_connection():
    with TestClient(app) as client:
        response = client.get("/ready")

        assert response.status_code == 200
        assert response.json()["database"] == "connected"
