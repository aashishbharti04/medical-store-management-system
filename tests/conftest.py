"""Shared pytest fixtures."""

from __future__ import annotations

import pytest

from medstore import create_app
from medstore.extensions import db as _db
from medstore.services import add_medicine, create_user


@pytest.fixture()
def app():
    app = create_app("testing")
    with app.app_context():
        _db.create_all()
        create_user("admin", "secret123", role="admin")
        add_medicine(name="Paracetamol 500mg", code="P500", gst=2, sgst=1.5, unit_cost=6, stock=10)
        yield app
        _db.session.remove()
        _db.drop_all()


@pytest.fixture()
def client(app):
    return app.test_client()


@pytest.fixture()
def auth_client(client):
    client.post("/login", data={"username": "admin", "password": "secret123"})
    return client
