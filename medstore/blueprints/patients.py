"""Patients blueprint: list, add, view, delete patient records."""

from __future__ import annotations

from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import login_required

from ..forms import PatientForm
from ..services import add_patient, delete_patient, list_patients

bp = Blueprint("patients", __name__, url_prefix="/patients")


@bp.route("/")
@login_required
def index():
    search = request.args.get("q", "").strip()
    patients = list_patients(search or None)
    return render_template("patients/list.html", patients=patients, search=search)


@bp.route("/new", methods=["GET", "POST"])
@login_required
def new():
    form = PatientForm()
    if form.validate_on_submit():
        add_patient(
            name=form.name.data,
            age=form.age.data,
            doctor_consulted=form.doctor_consulted.data,
            address=form.address.data,
            phone=form.phone.data,
        )
        flash("Patient record added.", "success")
        return redirect(url_for("patients.index"))
    return render_template("patients/form.html", form=form, title="Add patient")


@bp.route("/<int:patient_id>/delete", methods=["POST"])
@login_required
def delete(patient_id: int):
    if delete_patient(patient_id):
        flash("Patient record deleted.", "info")
    else:
        flash("Patient not found.", "danger")
    return redirect(url_for("patients.index"))
