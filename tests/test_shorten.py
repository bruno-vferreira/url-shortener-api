"""Tests for POST /shorten."""

from fastapi.testclient import TestClient


def test_shorten_creates_link(client: TestClient) -> None:
    response = client.post("/shorten", json={"url": "https://www.example.com/foo"})

    assert response.status_code == 201
    body = response.json()
    assert set(body.keys()) == {"slug", "short_url", "original_url"}
    assert len(body["slug"]) == 6
    assert body["original_url"] == "https://www.example.com/foo"
    assert body["short_url"].endswith(f"/{body['slug']}")


def test_shorten_rejects_invalid_url(client: TestClient) -> None:
    response = client.post("/shorten", json={"url": "not-a-url"})
    assert response.status_code == 422


def test_shorten_rejects_empty_url(client: TestClient) -> None:
    response = client.post("/shorten", json={"url": ""})
    assert response.status_code == 422


def test_shorten_generates_unique_slugs(client: TestClient) -> None:
    slugs = set()
    for _ in range(5):
        response = client.post("/shorten", json={"url": "https://example.com"})
        assert response.status_code == 201
        slugs.add(response.json()["slug"])
    assert len(slugs) == 5
