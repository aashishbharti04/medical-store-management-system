"""Dashboard blueprint: landing page with key metrics."""

from __future__ import annotations

from flask import Blueprint, render_template
from flask_login import login_required

from ..services import dashboard_stats, list_bills

bp = Blueprint("dashboard", __name__)


@bp.route("/")
@login_required
def index():
    stats = dashboard_stats()
    recent_bills = list_bills()[:5]
    return render_template("dashboard.html", stats=stats, recent_bills=recent_bills)
