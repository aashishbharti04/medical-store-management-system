"""Database models.

These ORM models consolidate the entities that were scattered across the
original scripts (``account_details``, ``patient_record``/``customers_details``,
``salary_record``, ``medicines_details`` and ``SS_bill``) into one coherent,
typed schema. SQLAlchemy gives us parameterized queries for free, eliminating
the SQL-injection holes in the legacy string-concatenated SQL.
"""

from __future__ import annotations

from datetime import datetime, timezone

from flask_login import UserMixin
from werkzeug.security import check_password_hash, generate_password_hash

from .extensions import db, login_manager


def _utcnow() -> datetime:
    return datetime.now(timezone.utc)


class User(UserMixin, db.Model):
    """An application user / staff account (was ``account_details``)."""

    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(60), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False, default="staff")
    created_at = db.Column(db.DateTime, default=_utcnow)

    def set_password(self, raw_password: str) -> None:
        """Hash and store a password. Plaintext is never persisted."""
        self.password_hash = generate_password_hash(raw_password)

    def check_password(self, raw_password: str) -> bool:
        return check_password_hash(self.password_hash, raw_password)

    @property
    def is_admin(self) -> bool:
        return self.role == "admin"

    def __repr__(self) -> str:  # pragma: no cover - debug helper
        return f"<User {self.username!r}>"


class Patient(db.Model):
    """A patient record (was ``patient_record``)."""

    __tablename__ = "patients"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False, index=True)
    age = db.Column(db.Integer, nullable=False)
    doctor_consulted = db.Column(db.String(120))
    address = db.Column(db.String(255))
    phone = db.Column(db.String(20))
    created_at = db.Column(db.DateTime, default=_utcnow)


class Employee(db.Model):
    """An employee / salary record (was ``salary_record``)."""

    __tablename__ = "employees"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False, index=True)
    profession = db.Column(db.String(120))
    salary = db.Column(db.Numeric(10, 2), nullable=False, default=0)
    address = db.Column(db.String(255))
    phone = db.Column(db.String(20))
    created_at = db.Column(db.DateTime, default=_utcnow)


class Customer(db.Model):
    """A customer account (was ``customers_details``)."""

    __tablename__ = "customers"

    id = db.Column(db.Integer, primary_key=True)
    account_number = db.Column(db.String(30), unique=True, nullable=False, index=True)
    name = db.Column(db.String(120), nullable=False)
    age = db.Column(db.Integer)
    address = db.Column(db.String(255))
    phone = db.Column(db.String(20))
    balance_amount = db.Column(db.Numeric(10, 2), nullable=False, default=0)
    created_at = db.Column(db.DateTime, default=_utcnow)


class Medicine(db.Model):
    """A medicine in the catalogue (was ``medicines_details``)."""

    __tablename__ = "medicines"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False, index=True)
    code = db.Column(db.String(30), unique=True, nullable=False)
    gst = db.Column(db.Numeric(6, 2), nullable=False, default=0)
    sgst = db.Column(db.Numeric(6, 2), nullable=False, default=0)
    unit_cost = db.Column(db.Numeric(10, 2), nullable=False, default=0)
    stock = db.Column(db.Integer, nullable=False, default=0)
    created_at = db.Column(db.DateTime, default=_utcnow)


class Bill(db.Model):
    """A customer bill header (was the per-row ``SS_bill``)."""

    __tablename__ = "bills"

    id = db.Column(db.Integer, primary_key=True)
    customer_id = db.Column(db.Integer, db.ForeignKey("customers.id"), nullable=True)
    customer_name = db.Column(db.String(120), nullable=False)
    total_amount = db.Column(db.Numeric(10, 2), nullable=False, default=0)
    created_at = db.Column(db.DateTime, default=_utcnow)

    customer = db.relationship("Customer", backref="bills")
    items = db.relationship(
        "BillItem", backref="bill", cascade="all, delete-orphan", lazy="selectin"
    )


class BillItem(db.Model):
    """A single line on a bill."""

    __tablename__ = "bill_items"

    id = db.Column(db.Integer, primary_key=True)
    bill_id = db.Column(db.Integer, db.ForeignKey("bills.id"), nullable=False)
    medicine_name = db.Column(db.String(120), nullable=False)
    medicine_code = db.Column(db.String(30))
    gst = db.Column(db.Numeric(6, 2), nullable=False, default=0)
    sgst = db.Column(db.Numeric(6, 2), nullable=False, default=0)
    unit_cost = db.Column(db.Numeric(10, 2), nullable=False, default=0)
    quantity = db.Column(db.Integer, nullable=False, default=1)
    line_total = db.Column(db.Numeric(10, 2), nullable=False, default=0)


@login_manager.user_loader
def load_user(user_id: str) -> User | None:
    return db.session.get(User, int(user_id))
