"""Medical Store Management System — Flask application factory."""

from __future__ import annotations

import os

from flask import Flask, render_template

from .config import INSTANCE_DIR, get_config
from .extensions import compress, csrf, db, limiter, login_manager

__version__ = "1.0.0"


def create_app(config_name: str | None = None) -> Flask:
    """Build and configure a Flask application instance."""
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(get_config(config_name))

    os.makedirs(INSTANCE_DIR, exist_ok=True)

    # --- Extensions -------------------------------------------------------
    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)
    compress.init_app(app)
    limiter.init_app(app)

    # --- Blueprints -------------------------------------------------------
    from .blueprints.auth import bp as auth_bp
    from .blueprints.billing import bp as billing_bp
    from .blueprints.customers import bp as customers_bp
    from .blueprints.dashboard import bp as dashboard_bp
    from .blueprints.employees import bp as employees_bp
    from .blueprints.medicines import bp as medicines_bp
    from .blueprints.patients import bp as patients_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(patients_bp)
    app.register_blueprint(customers_bp)
    app.register_blueprint(medicines_bp)
    app.register_blueprint(employees_bp)
    app.register_blueprint(billing_bp)

    _register_security_headers(app)
    _register_error_handlers(app)
    _register_context(app)

    return app


def _register_security_headers(app: Flask) -> None:
    """Add hardening headers (XSS, clickjacking, MIME-sniffing, etc.)."""

    @app.after_request
    def set_secure_headers(response):
        response.headers.setdefault("X-Content-Type-Options", "nosniff")
        response.headers.setdefault("X-Frame-Options", "DENY")
        response.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
        response.headers.setdefault(
            "Content-Security-Policy",
            "default-src 'self'; img-src 'self' data:; "
            "style-src 'self' 'unsafe-inline'; script-src 'self'; "
            "font-src 'self'; object-src 'none'; base-uri 'self'; frame-ancestors 'none'",
        )
        response.headers.setdefault(
            "Permissions-Policy", "geolocation=(), microphone=(), camera=()"
        )
        return response


def _register_error_handlers(app: Flask) -> None:
    @app.errorhandler(403)
    def forbidden(_e):
        return render_template("errors/error.html", code=403, message="Access denied."), 403

    @app.errorhandler(404)
    def not_found(_e):
        return render_template("errors/error.html", code=404, message="Page not found."), 404

    @app.errorhandler(429)
    def too_many(_e):
        return (
            render_template("errors/error.html", code=429, message="Too many requests."),
            429,
        )

    @app.errorhandler(500)
    def server_error(_e):
        db.session.rollback()
        return (
            render_template("errors/error.html", code=500, message="Something went wrong."),
            500,
        )


def _register_context(app: Flask) -> None:
    from datetime import datetime, timezone

    @app.context_processor
    def inject_globals():
        return {
            "app_version": __version__,
            "brand": "MedStore",
            "current_year": datetime.now(timezone.utc).year,
        }
