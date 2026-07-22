from fastapi.testclient import TestClient

from main import app


client = TestClient(app)


def test_health_endpoint():
    """Checked that the API is running."""

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_document():
    """Checked that the API creates and returns a document."""

    response = client.post(
        "/documents",
        json={
            "title": "Python Notes",
            "content": "Learning FastAPI",
        },
    )

    assert response.status_code == 200
    assert response.json() == {
        "id": 1,
        "title": "Python Notes",
        "content": "Learning FastAPI",
    }


def test_create_document_without_content():
    """Checked that missing required input is rejected."""

    response = client.post(
        "/documents",
        json={"title": "Python Notes"},
    )

    assert response.status_code == 422




    