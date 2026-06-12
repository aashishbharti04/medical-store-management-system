"""Authentication & access-control tests."""

from __future__ import annotations

from medstore.services import authenticate


def test_password_is_hashed_not_plaintext(app):
    from medstore.models import User

    user = authenticate("admin", "secret123")
    assert user is not None
    assert user.password_hash != "secret123"
    assert User.query.count() == 1


def test_authenticate_rejects_bad_password(app):
    assert authenticate("admin", "wrong") is None


def test_protected_route_redirects_when_anonymous(client):
    resp = client.get("/")
    assert resp.status_code == 302
    assert "/login" in resp.headers["Location"]


def test_login_then_dashboard(auth_client):
    resp = auth_client.get("/")
    assert resp.status_code == 200
    assert b"Dashboard" in resp.data


def test_open_redirect_is_blocked(client):
    client.post("/login", data={"username": "admin", "password": "secret123"})
    resp = client.get("/login?next=https://evil.example.com", follow_redirects=False)
    # Already authenticated → redirected to dashboard, never to the external host.
    assert "evil.example.com" not in resp.headers.get("Location", "")
