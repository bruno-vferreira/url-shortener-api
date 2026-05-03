"""Tests for GET /links pagination."""

from fastapi.testclient import TestClient


def test_links_empty_by_default(client: TestClient) -> None:
    response = client.get("/links")
    assert response.status_code == 200
    assert response.json() == []


def test_links_returns_all_created(client: TestClient) -> None:
    for i in range(3):
        client.post("/shorten", json={"url": f"https://example.com/{i}"})

    response = client.get("/links")
    assert response.status_code == 200
    assert len(response.json()) == 3


def test_links_pagination_skip_and_limit(client: TestClient) -> None:
    for i in range(5):
        client.post("/shorten", json={"url": f"https://example.com/{i}"})

    response = client.get("/links?skip=1&limit=2")
    assert response.status_code == 200
    body = response.json()
    assert len(body) == 2


def test_links_rejects_negative_skip(client: TestClient) -> None:
    response = client.get("/links?skip=-1")
    assert response.status_code == 422
