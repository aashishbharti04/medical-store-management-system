"""Seed the database with an admin user and demo data.

Usage:
    python -m scripts.seed

The admin credentials come from ADMIN_USERNAME / ADMIN_PASSWORD (see .env).
The demo medicines mirror the catalogue from the original project so the
sample billing flow works out of the box.
"""

from __future__ import annotations

import os

from medstore import create_app
from medstore.extensions import db
from medstore.services import add_medicine, create_user, get_user_by_username

DEMO_MEDICINES = [
    # name, code, gst, sgst, unit_cost, stock
    ("Paracetamol 250mg", "325674", 1.5, 1.0, 5.0, 120),
    ("Amoxicillin", "647890", 1.0, 1.0, 4.0, 80),
    ("Zinc Sulphide", "546783", 1.5, 0.5, 3.5, 60),
    ("Polodb 500mg", "568903", 3.0, 2.5, 10.0, 40),
    ("Paracetamol 500mg", "325679", 2.0, 1.5, 6.0, 100),
    ("Vicks Action 500", "250348", 1.0, 0.5, 5.0, 75),
    ("Dolo 500mg", "789541", 3.0, 2.5, 10.0, 90),
    ("Ferric Sulphide", "546784", 1.5, 0.5, 3.5, 50),
]


def seed() -> None:
    app = create_app()
    with app.app_context():
        db.create_all()

        username = os.environ.get("ADMIN_USERNAME", "admin")
        password = os.environ.get("ADMIN_PASSWORD", "admin123")
        if get_user_by_username(username):
            print(f"• Admin user '{username}' already exists — skipping.")
        else:
            create_user(username, password, role="admin")
            print(f"• Created admin user '{username}'.")

        created = 0
        for name, code, gst, sgst, cost, stock in DEMO_MEDICINES:
            try:
                add_medicine(name=name, code=code, gst=gst, sgst=sgst, unit_cost=cost, stock=stock)
                created += 1
            except ValueError:
                pass  # already seeded
        print(f"• Seeded {created} medicine(s).")
        print("\nDone. Start the app with:  python run.py")


if __name__ == "__main__":
    seed()
