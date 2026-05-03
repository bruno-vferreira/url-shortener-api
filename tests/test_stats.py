"""Tests for GET /stats/{slug}."""

from fastapi.testclient import TestClient


def test_stats_returns_link_data(client: TestClient) -> None:
    slug = client.post("/shorten", json={"url": "https://example.com/abc"}).json()["slug"]

    response = client.get(f"/stats/{slug}")

    assert response.status_code == 200
    body = response.json()
    assert body["slug"] == slug
    assert body["original_url"] == "https://example.com/abc"
    assert body["clicks"] == 0
    assert "created_at" in body


def test_stats_returns_404_for_unknown_slug(client: TestClient) -> None:
    response = client.get("/stats/doesnotexist")
    assert response.status_code == 404
    assert response.json()["detail"] == "Slug not found."
