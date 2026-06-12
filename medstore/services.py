"""Business-logic / service layer.

All database mutations funnel through these functions so the same logic backs
both the web dashboard and the CLI. Every query is parameterized by the ORM,
and monetary maths is centralised here (the legacy code recomputed totals
inline and inconsistently).
"""

from __future__ import annotations

from collections.abc import Iterable
from decimal import Decimal

from sqlalchemy import select

from .extensions import db
from .models import Bill, BillItem, Customer, Employee, Medicine, Patient, User


# --------------------------------------------------------------------------- #
# Users / authentication
# --------------------------------------------------------------------------- #
def create_user(username: str, password: str, role: str = "staff") -> User:
    username = username.strip()
    if not username or not password:
        raise ValueError("Username and password are required.")
    if get_user_by_username(username):
        raise ValueError(f"User '{username}' already exists.")
    user = User(username=username, role=role)
    user.set_password(password)
    db.session.add(user)
    db.session.commit()
    return user


def get_user_by_username(username: str) -> User | None:
    return db.session.scalar(select(User).where(User.username == username.strip()))


def authenticate(username: str, password: str) -> User | None:
    """Return the user if credentials are valid, else ``None``."""
    user = get_user_by_username(username)
    if user and user.check_password(password):
        return user
    return None


# --------------------------------------------------------------------------- #
# Patients
# --------------------------------------------------------------------------- #
def list_patients(search: str | None = None) -> list[Patient]:
    stmt = select(Patient).order_by(Patient.name)
    if search:
        stmt = stmt.where(Patient.name.ilike(f"%{search.strip()}%"))
    return list(db.session.scalars(stmt))


def add_patient(**data) -> Patient:
    patient = Patient(
        name=data["name"].strip(),
        age=int(data["age"]),
        doctor_consulted=(data.get("doctor_consulted") or "").strip() or None,
        address=(data.get("address") or "").strip() or None,
        phone=(data.get("phone") or "").strip() or None,
    )
    db.session.add(patient)
    db.session.commit()
    return patient


def delete_patient(patient_id: int) -> bool:
    patient = db.session.get(Patient, patient_id)
    if not patient:
        return False
    db.session.delete(patient)
    db.session.commit()
    return True


# --------------------------------------------------------------------------- #
# Employees / salaries
# --------------------------------------------------------------------------- #
def list_employees() -> list[Employee]:
    return list(db.session.scalars(select(Employee).order_by(Employee.name)))


def add_employee(**data) -> Employee:
    employee = Employee(
        name=data["name"].strip(),
        profession=(data.get("profession") or "").strip() or None,
        salary=Decimal(str(data.get("salary") or 0)),
        address=(data.get("address") or "").strip() or None,
        phone=(data.get("phone") or "").strip() or None,
    )
    db.session.add(employee)
    db.session.commit()
    return employee


def delete_employee(employee_id: int) -> bool:
    employee = db.session.get(Employee, employee_id)
    if not employee:
        return False
    db.session.delete(employee)
    db.session.commit()
    return True


# --------------------------------------------------------------------------- #
# Customers
# --------------------------------------------------------------------------- #
def list_customers() -> list[Customer]:
    return list(db.session.scalars(select(Customer).order_by(Customer.name)))


def get_customer_by_account(account_number: str) -> Customer | None:
    return db.session.scalar(
        select(Customer).where(Customer.account_number == str(account_number).strip())
    )


def add_customer(**data) -> Customer:
    account_number = str(data["account_number"]).strip()
    if get_customer_by_account(account_number):
        raise ValueError(f"Account '{account_number}' already exists.")
    customer = Customer(
        account_number=account_number,
        name=data["name"].strip(),
        age=int(data["age"]) if data.get("age") not in (None, "") else None,
        address=(data.get("address") or "").strip() or None,
        phone=(data.get("phone") or "").strip() or None,
        balance_amount=Decimal(str(data.get("balance_amount") or 0)),
    )
    db.session.add(customer)
    db.session.commit()
    return customer


def delete_customer(customer_id: int) -> bool:
    customer = db.session.get(Customer, customer_id)
    if not customer:
        return False
    db.session.delete(customer)
    db.session.commit()
    return True


# --------------------------------------------------------------------------- #
# Medicines
# --------------------------------------------------------------------------- #
def list_medicines(search: str | None = None) -> list[Medicine]:
    stmt = select(Medicine).order_by(Medicine.name)
    if search:
        stmt = stmt.where(Medicine.name.ilike(f"%{search.strip()}%"))
    return list(db.session.scalars(stmt))


def get_medicine_by_name(name: str) -> Medicine | None:
    return db.session.scalar(select(Medicine).where(Medicine.name.ilike(name.strip())))


def add_medicine(**data) -> Medicine:
    code = str(data["code"]).strip()
    if db.session.scalar(select(Medicine).where(Medicine.code == code)):
        raise ValueError(f"Medicine code '{code}' already exists.")
    medicine = Medicine(
        name=data["name"].strip(),
        code=code,
        gst=Decimal(str(data.get("gst") or 0)),
        sgst=Decimal(str(data.get("sgst") or 0)),
        unit_cost=Decimal(str(data.get("unit_cost") or 0)),
        stock=int(data.get("stock") or 0),
    )
    db.session.add(medicine)
    db.session.commit()
    return medicine


def delete_medicine(medicine_id: int) -> bool:
    medicine = db.session.get(Medicine, medicine_id)
    if not medicine:
        return False
    db.session.delete(medicine)
    db.session.commit()
    return True


# --------------------------------------------------------------------------- #
# Billing
# --------------------------------------------------------------------------- #
def _line_total(medicine: Medicine, quantity: int) -> Decimal:
    """Cost-per-item * quantity, inclusive of GST + SGST."""
    taxed_unit = medicine.unit_cost + medicine.gst + medicine.sgst
    return (taxed_unit * Decimal(quantity)).quantize(Decimal("0.01"))


def create_bill(customer_name: str, line_items: Iterable[dict]) -> Bill:
    """Create a bill from ``[{medicine_name, quantity}, ...]``.

    Unknown medicines raise ``ValueError``; stock is decremented atomically.
    """
    customer_name = customer_name.strip()
    if not customer_name:
        raise ValueError("Customer name is required.")

    bill = Bill(customer_name=customer_name, total_amount=Decimal("0.00"))
    customer = get_customer_by_account(customer_name) or db.session.scalar(
        select(Customer).where(Customer.name.ilike(customer_name))
    )
    if customer:
        bill.customer_id = customer.id

    total = Decimal("0.00")
    items: list[BillItem] = []
    for raw in line_items:
        name = str(raw["medicine_name"]).strip()
        quantity = int(raw["quantity"])
        if quantity <= 0:
            raise ValueError("Quantity must be a positive integer.")
        medicine = get_medicine_by_name(name)
        if not medicine:
            raise ValueError(f"Medicine '{name}' not found in catalogue.")
        if medicine.stock < quantity:
            raise ValueError(
                f"Insufficient stock for '{medicine.name}' "
                f"(have {medicine.stock}, need {quantity})."
            )
        line_total = _line_total(medicine, quantity)
        total += line_total
        medicine.stock -= quantity
        items.append(
            BillItem(
                medicine_name=medicine.name,
                medicine_code=medicine.code,
                gst=medicine.gst,
                sgst=medicine.sgst,
                unit_cost=medicine.unit_cost,
                quantity=quantity,
                line_total=line_total,
            )
        )

    bill.items = items
    bill.total_amount = total.quantize(Decimal("0.01"))
    db.session.add(bill)
    db.session.commit()
    return bill


def list_bills() -> list[Bill]:
    return list(db.session.scalars(select(Bill).order_by(Bill.created_at.desc())))


# --------------------------------------------------------------------------- #
# Dashboard metrics
# --------------------------------------------------------------------------- #
def dashboard_stats() -> dict:
    return {
        "patients": db.session.scalar(select(db.func.count(Patient.id))) or 0,
        "customers": db.session.scalar(select(db.func.count(Customer.id))) or 0,
        "medicines": db.session.scalar(select(db.func.count(Medicine.id))) or 0,
        "employees": db.session.scalar(select(db.func.count(Employee.id))) or 0,
        "bills": db.session.scalar(select(db.func.count(Bill.id))) or 0,
        "revenue": db.session.scalar(select(db.func.coalesce(db.func.sum(Bill.total_amount), 0)))
        or 0,
    }
