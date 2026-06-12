"""Customers blueprint: list, add, delete customer accounts."""

from __future__ import annotations

from flask import Blueprint, flash, redirect, render_template, url_for
from flask_login import login_required

from ..forms import CustomerForm
from ..services import add_customer, delete_customer, list_customers

bp = Blueprint("customers", __name__, url_prefix="/customers")


@bp.route("/")
@login_required
def index():
    return render_template("customers/list.html", customers=list_customers())


@bp.route("/new", methods=["GET", "POST"])
@login_required
def new():
    form = CustomerForm()
    if form.validate_on_submit():
        try:
            add_customer(
                account_number=form.account_number.data,
                name=form.name.data,
                age=form.age.data,
                address=form.address.data,
                phone=form.phone.data,
                balance_amount=form.balance_amount.data,
            )
            flash("Customer account created.", "success")
            return redirect(url_for("customers.index"))
        except ValueError as exc:
            flash(str(exc), "danger")
    return render_template("customers/form.html", form=form, title="Add customer")


@bp.route("/<int:customer_id>/delete", methods=["POST"])
@login_required
def delete(customer_id: int):
    if delete_customer(customer_id):
        flash("Customer deleted.", "info")
    else:
        flash("Customer not found.", "danger")
    return redirect(url_for("customers.index"))
