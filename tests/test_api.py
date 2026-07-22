"""Tests the Golden Quill API endpoints."""

import pytest
from fastapi.testclient import TestClient

import main
from document_manager import DocumentManager


@pytest.fixture
def client(monkeypatch) -> TestClient:
    """Create an API client with fresh data for each test."""

    monkeypatch.setattr(main, "manager", DocumentManager())
    return TestClient(main.app)


def test_health_endpoint(client: TestClient):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_document(client: TestClient):
    response = client.post(
        "/documents",
        json={
            "title": "Python Notes",
            "content": "Learning FastAPI",
        },
    )

    assert response.status_code == 201
    assert response.json() == {
        "id": 1,
        "title": "Python Notes",
        "content": "Learning FastAPI",
    }


def test_create_document_without_content(client: TestClient):
    response = client.post(
        "/documents",
        json={"title": "Python Notes"},
    )

    assert response.status_code == 422


def test_create_document_with_empty_title(client: TestClient):
    response = client.post(
        "/documents",
        json={
            "title": "   ",
            "content": "Learning FastAPI",
        },
    )

    assert response.status_code == 400
    assert response.json() == {
        "detail": "Document title cannot be empty"
    }


def test_list_documents(client: TestClient):
    client.post(
        "/documents",
        json={
            "title": "Python Notes",
            "content": "Learning FastAPI",
        },
    )

    response = client.get("/documents")

    assert response.status_code == 200
    assert response.json() == [
        {
            "id": 1,
            "title": "Python Notes",
            "content": "Learning FastAPI",
        }
    ]


def test_get_document(client: TestClient):
    client.post(
        "/documents",
        json={
            "title": "Python Notes",
            "content": "Learning FastAPI",
        },
    )

    response = client.get("/documents/1")

    assert response.status_code == 200
    assert response.json()["title"] == "Python Notes"


def test_get_missing_document(client: TestClient):
    response = client.get("/documents/999")

    assert response.status_code == 404
    assert response.json() == {
        "detail": "Document not found"
    }


def test_search_documents(client: TestClient):
    client.post(
        "/documents",
        json={
            "title": "Python Notes",
            "content": "Learning FastAPI",
        },
    )

    response = client.get(
        "/documents/search",
        params={"keyword": "python"},
    )

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_delete_document(client: TestClient):
    client.post(
        "/documents",
        json={
            "title": "Python Notes",
            "content": "Learning FastAPI",
        },
    )

    delete_response = client.delete("/documents/1")
    get_response = client.get("/documents/1")

    assert delete_response.status_code == 204
    assert get_response.status_code == 404


