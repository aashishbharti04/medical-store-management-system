"""Security-focused tests."""

from __future__ import annotations


def test_security_headers_present(auth_client):
    resp = auth_client.get("/")
    assert resp.headers["X-Content-Type-Options"] == "nosniff"
    assert resp.headers["X-Frame-Options"] == "DENY"
    assert "Content-Security-Policy" in resp.headers


def test_sql_injection_in_search_is_harmless(auth_client):
    # The legacy code concatenated this straight into SQL. Parameterized
    # queries mean it is treated as a literal search string, not executed.
    resp = auth_client.get("/patients/?q=' OR '1'='1")
    assert resp.status_code == 200


def test_404_returns_branded_error_page(auth_client):
    resp = auth_client.get("/does-not-exist")
    assert resp.status_code == 404
    assert b"404" in resp.data
