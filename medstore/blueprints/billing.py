"""Billing blueprint: create bills and view billing history."""

from __future__ import annotations

from flask import Blueprint, flash, redirect, render_template, url_for
from flask_login import login_required

from ..forms import BillItemForm
from ..services import create_bill, list_bills, list_medicines

bp = Blueprint("billing", __name__, url_prefix="/billing")


@bp.route("/")
@login_required
def index():
    return render_template("billing/list.html", bills=list_bills())


@bp.route("/new", methods=["GET", "POST"])
@login_required
def new():
    form = BillItemForm()
    if form.validate_on_submit():
        try:
            bill = create_bill(
                form.customer_name.data,
                [{"medicine_name": form.medicine_name.data, "quantity": form.quantity.data}],
            )
            flash(f"Bill #{bill.id} created — total ₹{bill.total_amount}.", "success")
            return redirect(url_for("billing.index"))
        except ValueError as exc:
            flash(str(exc), "danger")
    return render_template(
        "billing/form.html", form=form, title="New bill", medicines=list_medicines()
    )
