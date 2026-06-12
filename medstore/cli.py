"""Command-line interface — the modern, secure replacement for the original
``MAIN.py`` / ``source code/main.py`` console programs.

It preserves the original menu-driven workflow (login → patients / salary /
customers / medicines / billing) but runs on the same secure service layer as
the web dashboard: hashed passwords, parameterized queries and validated input.
"""

from __future__ import annotations

import getpass
import sys
from datetime import datetime

from . import create_app
from .extensions import db
from .services import (
    add_customer,
    add_employee,
    add_patient,
    authenticate,
    create_bill,
    delete_patient,
    list_medicines,
    list_patients,
)

LINE = "=" * 56


def _prompt(label: str, cast=str, allow_blank: bool = True):
    """Prompt until a valid value is entered (no crashes on bad input)."""
    while True:
        raw = input(f"{label}: ").strip()
        if not raw and allow_blank:
            return None
        try:
            return cast(raw)
        except (ValueError, TypeError):
            print("  ! Invalid value, please try again.")


def _login() -> bool:
    print("\nSign in")
    username = input("Username: ").strip()
    password = getpass.getpass("Password: ")
    user = authenticate(username, password)
    if user:
        print(f"\n  Login successful. Welcome, {user.username}!\n")
        return True
    print("\n  ! Invalid username or password.\n")
    return False


def _patient_menu() -> None:
    print("\n-- Add patient --")
    add_patient(
        name=_prompt("Name", str, allow_blank=False),
        age=_prompt("Age", int, allow_blank=False),
        doctor_consulted=_prompt("Doctor consulted"),
        address=_prompt("Address"),
        phone=_prompt("Phone"),
    )
    print("  Patient record added.")


def _salary_menu() -> None:
    print("\n-- Add employee / salary --")
    add_employee(
        name=_prompt("Employee name", str, allow_blank=False),
        profession=_prompt("Profession"),
        salary=_prompt("Salary", float, allow_blank=False),
        address=_prompt("Address"),
        phone=_prompt("Phone"),
    )
    print("  Employee record added.")


def _view_patient() -> None:
    name = input("\nPatient name to search: ").strip()
    results = list_patients(name)
    if not results:
        print("  No matching patients.")
        return
    for p in results:
        print(f"\n  Name   : {p.name}")
        print(f"  Age    : {p.age}")
        print(f"  Doctor : {p.doctor_consulted or '-'}")
        print(f"  Address: {p.address or '-'}")
        print(f"  Phone  : {p.phone or '-'}")


def _delete_patient() -> None:
    name = input("\nPatient name to delete: ").strip()
    matches = list_patients(name)
    if not matches:
        print("  No matching patients.")
        return
    for p in matches:
        delete_patient(p.id)
    print(f"  Deleted {len(matches)} record(s).")


def _customer_menu() -> None:
    print("\n-- New customer account --")
    try:
        add_customer(
            account_number=_prompt("Account number", str, allow_blank=False),
            name=_prompt("Name", str, allow_blank=False),
            age=_prompt("Age", int),
            address=_prompt("Address"),
            phone=_prompt("Phone"),
            balance_amount=_prompt("Balance amount", float) or 0,
        )
        print("  Account created.")
    except ValueError as exc:
        print(f"  ! {exc}")


def _billing_menu() -> None:
    print("\n-- Create bill --")
    customer = _prompt("Customer name", str, allow_blank=False)
    count = _prompt("Number of medicines", int, allow_blank=False)
    items = []
    for i in range(count):
        med = _prompt(f"  Medicine #{i + 1} name", str, allow_blank=False)
        qty = _prompt("  Quantity", int, allow_blank=False)
        items.append({"medicine_name": med, "quantity": qty})
    try:
        bill = create_bill(customer, items)
        print(f"\n  Bill #{bill.id} created. Total: {bill.total_amount}")
    except ValueError as exc:
        print(f"  ! {exc}")


def _list_medicines() -> None:
    print("\n-- Medicines --")
    for m in list_medicines():
        print(f"  - {m.name} ({m.unit_cost})")


def _dashboard_loop() -> None:
    actions = {
        "1": ("Add patient record", _patient_menu),
        "2": ("Add salary record", _salary_menu),
        "3": ("View patient detail", _view_patient),
        "4": ("Delete patient detail", _delete_patient),
        "5": ("New customer account", _customer_menu),
        "6": ("List medicines", _list_medicines),
        "7": ("Create bill", _billing_menu),
        "0": ("Sign out", None),
    }
    while True:
        print("\nMenu")
        for key, (label, _) in actions.items():
            print(f"  {key}. {label}")
        choice = input("Choose an option: ").strip()
        if choice == "0":
            print("\nThank you, visit again!\n")
            return
        action = actions.get(choice)
        if not action:
            print("  ! Unknown option.")
            continue
        try:
            action[1]()
            db.session.commit()
        except Exception as exc:  # noqa: BLE001 - surface a friendly message
            db.session.rollback()
            print(f"  ! Error: {exc}")


def main() -> int:
    """Entry point for ``medstore-cli`` / ``python -m medstore.cli``."""
    app = create_app()
    with app.app_context():
        db.create_all()
        print(LINE)
        print("        WELCOME TO MEDSTORE MANAGEMENT SYSTEM")
        print(f"        {datetime.now().strftime('%a, %d %b %Y %H:%M:%S')}")
        print(LINE)
        print("\n1. Login\n2. Exit")
        if input("\nEnter your choice: ").strip() != "1":
            return 0
        if _login():
            _dashboard_loop()
    return 0


if __name__ == "__main__":
    sys.exit(main())
