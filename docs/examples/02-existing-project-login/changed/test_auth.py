import sqlite3

import pytest
from fastapi.testclient import TestClient
from sqlmodel import SQLModel

from app import auth
from app.db import DATABASE_URL, engine
from app.main import app

EMAIL, PASSWORD = "ada@example.com", "correct horse battery"


@pytest.fixture()
def client():
    SQLModel.metadata.drop_all(engine)
    SQLModel.metadata.create_all(engine)
    auth.limiter.reset()
    with TestClient(app, base_url="https://testserver", follow_redirects=False) as c:
        yield c


def signup(client, email=EMAIL, password=PASSWORD):
    return client.post("/auth/signup", json={"email": email, "password": password})


def login(client, email=EMAIL, password=PASSWORD):
    return client.post("/auth/login", json={"email": email, "password": password})


def test_signup_login_me(client):
    assert signup(client).status_code == 201
    client.cookies.clear()
    res = login(client)
    assert res.status_code == 200
    cookie = res.headers["set-cookie"].lower()
    for flag in ("httponly", "secure", "samesite=lax"):
        assert flag in cookie
    me = client.get("/me")
    assert me.status_code == 200
    assert me.json()["email"] == EMAIL
    assert "password" not in str(me.json()).lower()


def test_same_error_for_wrong_password_and_unknown_email(client):
    signup(client)
    client.cookies.clear()
    wrong = login(client, password="not the password")
    unknown = login(client, email="nobody@example.com")
    assert wrong.status_code == unknown.status_code == 401
    assert wrong.json() == unknown.json()


def test_rate_limit_after_five_failures(client):
    signup(client)
    client.cookies.clear()
    codes = [login(client, password=f"wrong-{i}").status_code for i in range(6)]
    assert codes[:5] == [401] * 5
    assert codes[5] == 429
    assert login(client).status_code == 429  # even the right password waits out the window


def test_logout_kills_session_server_side(client):
    signup(client)
    token = client.cookies.get(auth.COOKIE_NAME)
    assert client.post("/auth/logout").status_code == 204
    client.cookies.set(auth.COOKIE_NAME, token)  # replay the old cookie
    assert client.get("/me").status_code == 401


def test_me_requires_auth(client):
    res = client.get("/me")
    assert res.status_code == 401
    assert res.json()["error"]["code"] == "not_authenticated"


def test_my_links_and_anonymous_still_work(client):
    anon = client.post("/links", json={"url": "https://example.com/anon"})
    assert anon.status_code == 201
    signup(client)
    mine = client.post("/links", json={"url": "https://example.com/mine"}).json()["code"]
    listed = client.get("/me/links").json()
    assert [item["code"] for item in listed] == [mine]


def test_upgrade_from_previous_schema():
    path = DATABASE_URL.removeprefix("sqlite:///")
    SQLModel.metadata.drop_all(engine)
    con = sqlite3.connect(path)
    con.execute("CREATE TABLE link (id INTEGER PRIMARY KEY, code VARCHAR(16) UNIQUE NOT NULL, "
                "url VARCHAR(2048) UNIQUE NOT NULL, clicks INTEGER NOT NULL, created_at DATETIME NOT NULL)")
    con.execute("INSERT INTO link (code, url, clicks, created_at) VALUES "
                "('OldCode', 'https://example.com/old', 0, '2026-01-01 00:00:00')")
    con.commit()
    con.close()
    with TestClient(app, base_url="https://testserver", follow_redirects=False) as c:
        hop = c.get("/OldCode")
        assert hop.status_code == 307
        assert hop.headers["location"] == "https://example.com/old"
