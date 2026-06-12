# Folder Structure

```
medical-store-management-system/
│
├── medstore/                     # Main application package
│   ├── __init__.py               # App factory, security headers, error handlers, context
│   ├── config.py                 # Environment-driven configuration (dev/test/prod)
│   ├── extensions.py             # Flask extension singletons (db, login, csrf, limiter…)
│   ├── models.py                 # SQLAlchemy ORM models
│   ├── services.py               # Business logic shared by web + CLI
│   ├── forms.py                  # WTForms validation classes
│   ├── cli.py                    # Modernised, secure console application
│   │
│   ├── blueprints/               # Feature-oriented Flask route modules
│   │   ├── auth.py               # Login / logout (rate limited)
│   │   ├── dashboard.py          # Metrics landing page
│   │   ├── patients.py
│   │   ├── customers.py
│   │   ├── medicines.py
│   │   ├── employees.py
│   │   └── billing.py
│   │
│   ├── templates/                # Jinja2 templates
│   │   ├── base.html             # HTML document shell
│   │   ├── dashboard.html
│   │   ├── auth/login.html
│   │   ├── patients/ customers/ medicines/ employees/ billing/   # list.html + form.html
│   │   ├── errors/error.html     # Branded error page (403/404/429/500)
│   │   └── components/           # shell, footer, icons, flashes, form fields
│   │
│   └── static/
│       ├── css/styles.css        # Design system (light/dark, responsive, animations)
│       ├── js/app.js             # Theme toggle, sidebar, flash dismissal
│       └── img/favicon.svg
│
├── scripts/
│   ├── seed.py                   # Create admin user + demo data
│   └── screenshots.py            # Generate README screenshots (Playwright)
│
├── tests/                        # pytest suite
│   ├── conftest.py               # Fixtures (app, client, auth_client)
│   ├── test_auth.py
│   ├── test_services.py
│   └── test_security.py
│
├── docs/                         # Documentation
│   ├── ARCHITECTURE.md
│   ├── FOLDER_STRUCTURE.md
│   ├── API.md
│   ├── DEPLOYMENT.md
│   ├── DEVELOPMENT.md
│   └── screenshots/              # PNGs used in the README
│
├── legacy/                       # Original project files, preserved for reference
│
├── .github/
│   ├── workflows/                # CI + CodeQL
│   ├── ISSUE_TEMPLATE/           # Bug report, feature request, config
│   └── PULL_REQUEST_TEMPLATE.md
│
├── instance/                     # Local SQLite DB (gitignored, created at runtime)
├── run.py                        # Web dev entry point + `flask init-db`
├── requirements.txt              # Runtime dependencies
├── requirements-dev.txt          # + test/lint/format tools
├── pyproject.toml                # Packaging + tool config (ruff/black/mypy/pytest)
├── .env.example                  # Sample environment configuration
├── .gitignore
├── README.md  LICENSE  CHANGELOG.md  CONTRIBUTING.md  CODE_OF_CONDUCT.md  SECURITY.md
└── document/                     # Original project report & presentation
```

## Conventions
- **One blueprint per domain.** Routes stay thin; logic lives in `services.py`.
- **Templates mirror blueprints.** Each domain folder has `list.html` + `form.html`.
- **No build step** for the frontend — plain CSS/JS keeps the project easy to run.
- **Secrets** live only in `.env` (never committed); `.env.example` documents them.
