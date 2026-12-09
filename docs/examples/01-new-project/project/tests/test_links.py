import pytest
from fastapi.testclient import TestClient
from sqlmodel import SQLModel

from app.db import engine
from app.main import app


@pytest.fixture()
def client():
    SQLModel.metadata.drop_all(engine)
    SQLModel.metadata.create_all(engine)
    with TestClient(app, follow_redirects=False) as c:
        yield c


def shorten(client, url):
    return client.post("/links", json={"url": url})


def test_create_and_redirect(client):
    res = shorten(client, "https://example.com/a/very/long/path?x=1")
    assert res.status_code == 201
    code = res.json()["code"]
    assert len(code) == 7
    hop = client.get(f"/{code}")
    assert hop.status_code == 307
    assert hop.headers["location"] == "https://example.com/a/very/long/path?x=1"


def test_idempotent_create(client):
    first = shorten(client, "https://example.com/same")
    second = shorten(client, "https://example.com/same")
    assert second.status_code == 200
    assert first.json()["code"] == second.json()["code"]


@pytest.mark.parametrize("bad", [
    "javascript:alert(1)",
    "data:text/html,<script>alert(1)</script>",
    "ftp://example.com/file",
    "https://example.com/" + "a" * 2100,
    "not a url",
])
def test_rejects_unsafe_or_invalid_urls(client, bad):
    res = shorten(client, bad)
    assert res.status_code == 422
    assert res.json()["error"]["code"] == "invalid_request"


def test_unknown_code_is_404_with_error_shape(client):
    res = client.get("/zzzzzzz")
    assert res.status_code == 404
    assert res.json() == {"error": {"code": "not_found", "message": "No link with that code."}}


def test_clicks_are_counted(client):
    code = shorten(client, "https://example.com/count").json()["code"]
    for _ in range(3):
        client.get(f"/{code}")
    stats = client.get(f"/links/{code}")
    assert stats.status_code == 200
    assert stats.json()["clicks"] == 3


def test_created_at_is_utc_with_offset(client):
    body = shorten(client, "https://example.com/time").json()
    assert body["created_at"].endswith("Z") or body["created_at"].endswith("+00:00")
