"""Development entry point for the web dashboard.

    python run.py            # start the dev server
    flask --app run run      # alternative via the Flask CLI

For production, use a WSGI server (see docs/DEPLOYMENT.md):
    gunicorn "medstore:create_app()"
"""

from __future__ import annotations

import os

from medstore import create_app
from medstore.extensions import db

app = create_app()


@app.cli.command("init-db")
def init_db_command() -> None:
    """Create database tables."""
    with app.app_context():
        db.create_all()
    print("Database initialised.")


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(
        host=os.environ.get("HOST", "127.0.0.1"),
        port=int(os.environ.get("PORT", "5000")),
        debug=app.config.get("DEBUG", False),
    )
