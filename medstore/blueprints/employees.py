"""Employees blueprint: salary records."""

from __future__ import annotations

from flask import Blueprint, flash, redirect, render_template, url_for
from flask_login import login_required

from ..forms import EmployeeForm
from ..services import add_employee, delete_employee, list_employees

bp = Blueprint("employees", __name__, url_prefix="/employees")


@bp.route("/")
@login_required
def index():
    return render_template("employees/list.html", employees=list_employees())


@bp.route("/new", methods=["GET", "POST"])
@login_required
def new():
    form = EmployeeForm()
    if form.validate_on_submit():
        add_employee(
            name=form.name.data,
            profession=form.profession.data,
            salary=form.salary.data,
            address=form.address.data,
            phone=form.phone.data,
        )
        flash("Employee record saved.", "success")
        return redirect(url_for("employees.index"))
    return render_template("employees/form.html", form=form, title="Add employee")


@bp.route("/<int:employee_id>/delete", methods=["POST"])
@login_required
def delete(employee_id: int):
    if delete_employee(employee_id):
        flash("Employee deleted.", "info")
    else:
        flash("Employee not found.", "danger")
    return redirect(url_for("employees.index"))
