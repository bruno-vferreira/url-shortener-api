"""Tests for DELETE /links/{slug}."""

from fastapi.testclient import TestClient


def test_delete_removes_link(client: TestClient) -> None:
    slug = client.post("/shorten", json={"url": "https://example.com"}).json()["slug"]

    response = client.delete(f"/links/{slug}")
    assert response.status_code == 204
    assert response.content == b""

    follow_up = client.get(f"/stats/{slug}")
    assert follow_up.status_code == 404


def test_delete_returns_404_for_unknown_slug(client: TestClient) -> None:
    response = client.delete("/links/doesnotexist")
    assert response.status_code == 404
    assert response.json()["detail"] == "Slug not found."
