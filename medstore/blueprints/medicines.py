"""Medicines blueprint: catalogue management."""

from __future__ import annotations

from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import login_required

from ..forms import MedicineForm
from ..services import add_medicine, delete_medicine, list_medicines

bp = Blueprint("medicines", __name__, url_prefix="/medicines")


@bp.route("/")
@login_required
def index():
    search = request.args.get("q", "").strip()
    medicines = list_medicines(search or None)
    return render_template("medicines/list.html", medicines=medicines, search=search)


@bp.route("/new", methods=["GET", "POST"])
@login_required
def new():
    form = MedicineForm()
    if form.validate_on_submit():
        try:
            add_medicine(
                name=form.name.data,
                code=form.code.data,
                gst=form.gst.data,
                sgst=form.sgst.data,
                unit_cost=form.unit_cost.data,
                stock=form.stock.data,
            )
            flash("Medicine added to catalogue.", "success")
            return redirect(url_for("medicines.index"))
        except ValueError as exc:
            flash(str(exc), "danger")
    return render_template("medicines/form.html", form=form, title="Add medicine")


@bp.route("/<int:medicine_id>/delete", methods=["POST"])
@login_required
def delete(medicine_id: int):
    if delete_medicine(medicine_id):
        flash("Medicine deleted.", "info")
    else:
        flash("Medicine not found.", "danger")
    return redirect(url_for("medicines.index"))
