"""Tests for GET /{slug} redirect behavior."""

from fastapi.testclient import TestClient


def test_redirect_returns_302_to_original_url(client: TestClient) -> None:
    created = client.post("/shorten", json={"url": "https://www.example.com/foo"}).json()
    slug = created["slug"]

    response = client.get(f"/{slug}")

    assert response.status_code == 302
    assert response.headers["location"] == "https://www.example.com/foo"


def test_redirect_increments_click_counter(client: TestClient) -> None:
    slug = client.post("/shorten", json={"url": "https://example.com"}).json()["slug"]

    for _ in range(3):
        client.get(f"/{slug}")

    stats = client.get(f"/stats/{slug}").json()
    assert stats["clicks"] == 3


def test_redirect_returns_404_for_unknown_slug(client: TestClient) -> None:
    response = client.get("/doesnotexist")
    assert response.status_code == 404
    assert response.json()["detail"] == "Slug not found."
