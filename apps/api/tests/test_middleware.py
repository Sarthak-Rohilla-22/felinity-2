from uuid import UUID

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_request_id():
    response = client.get("/health")
    request_id = response.headers["X-Request-ID"]
    assert UUID(request_id).version == 4


def test_unique_request_ids():
    first = client.get("/health")
    second = client.get("/health")

    assert first.headers["X-Request-ID"] != second.headers["X-Request-ID"]


def test_allowed_origin():
    response = client.get(
        "/health",
        headers={"Origin": "http://localhost:3000"},
    )

    assert response.headers["Access-Control-Allow-Origin"] == "http://localhost:3000"


def test_disallowed_origin():
    response = client.get(
        "/health",
        headers={"Origin": "https://example.com"},
    )

    assert "Access-Control-Allow-Origin" not in response.headers
