"""Business-logic tests for the service layer."""

from __future__ import annotations

import pytest

from medstore.services import (
    add_customer,
    add_patient,
    create_bill,
    create_user,
    dashboard_stats,
    list_patients,
)


def test_add_and_search_patient(app):
    add_patient(name="John Doe", age=30, phone="9990001111")
    results = list_patients("john")
    assert len(results) == 1
    assert results[0].name == "John Doe"


def test_duplicate_user_rejected(app):
    with pytest.raises(ValueError):
        create_user("admin", "another")  # admin already exists from fixture


def test_duplicate_customer_account_rejected(app):
    add_customer(account_number="ACC1", name="Jane", balance_amount=100)
    with pytest.raises(ValueError):
        add_customer(account_number="ACC1", name="Jane Two")


def test_create_bill_computes_taxed_total_and_decrements_stock(app):
    # Paracetamol 500mg: unit 6 + gst 2 + sgst 1.5 = 9.5 each.
    bill = create_bill("Walk-in", [{"medicine_name": "Paracetamol 500mg", "quantity": 2}])
    assert float(bill.total_amount) == pytest.approx(19.0)
    assert len(bill.items) == 1

    from medstore.services import get_medicine_by_name

    assert get_medicine_by_name("Paracetamol 500mg").stock == 8


def test_create_bill_rejects_unknown_medicine(app):
    with pytest.raises(ValueError):
        create_bill("Walk-in", [{"medicine_name": "Nonexistent", "quantity": 1}])


def test_create_bill_rejects_overselling(app):
    with pytest.raises(ValueError):
        create_bill("Walk-in", [{"medicine_name": "Paracetamol 500mg", "quantity": 999}])


def test_dashboard_stats_shape(app):
    stats = dashboard_stats()
    assert set(stats) == {"patients", "customers", "medicines", "employees", "bills", "revenue"}
    assert stats["medicines"] == 1
