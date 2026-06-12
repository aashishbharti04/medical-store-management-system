# Architecture

MedStore is a small, layered Flask application designed so that the **web
dashboard** and the **CLI** share a single, secure core. This keeps behaviour
consistent and avoids duplicating business logic.

## High-level diagram

```
                 ┌─────────────────────┐     ┌─────────────────────┐
                 │   Web (Flask routes) │     │   CLI (medstore.cli)│
                 │   blueprints/*.py    │     │                     │
                 └──────────┬───────────┘     └──────────┬──────────┘
                            │  (forms, templates)         │  (prompts)
                            └──────────────┬──────────────┘
                                           ▼
                            ┌─────────────────────────────┐
                            │   Service layer (services.py)│  ← business logic
                            │   validation, billing maths  │
                            └──────────────┬──────────────┘
                                           ▼
                            ┌─────────────────────────────┐
                            │   Models (SQLAlchemy ORM)    │  ← parameterized
                            └──────────────┬──────────────┘
                                           ▼
                            ┌─────────────────────────────┐
                            │  Database: SQLite / MySQL     │
                            └─────────────────────────────┘
```

## Layers

### 1. Presentation
- **Web:** Flask blueprints in `medstore/blueprints/` map URLs to handlers.
  Each handler renders a Jinja2 template and never talks to the database
  directly — it calls the service layer. Reusable UI lives in
  `templates/components/` (app shell, footer, icons, flashes, form fields).
- **CLI:** `medstore/cli.py` provides the original menu-driven workflow on top
  of the same services.

### 2. Application / Services
- `medstore/services.py` is the single source of truth for business operations
  (create patient, create bill, compute taxed totals, decrement stock, etc.).
- `medstore/forms.py` defines WTForms classes for server-side validation and
  CSRF on the web side.

### 3. Domain / Data
- `medstore/models.py` defines SQLAlchemy models. All persistence flows through
  the ORM, which parameterizes queries and eliminates SQL injection.

### 4. Cross-cutting
- `medstore/__init__.py` is the **application factory**: it wires extensions,
  registers blueprints, installs security headers and error handlers.
- `medstore/config.py` provides environment-driven configuration with safe
  defaults (SQLite) and a production profile.
- `medstore/extensions.py` holds extension singletons (`db`, `login_manager`,
  `csrf`, `limiter`, `compress`) to avoid circular imports.

## Request lifecycle (web)

1. Request hits a blueprint route (login required via Flask-Login).
2. CSRF token validated (Flask-WTF) for state-changing requests.
3. Form data validated by WTForms.
4. Handler calls a service function.
5. Service performs validation + ORM operations, commits.
6. Template renders; an `after_request` hook attaches security headers.

## Security architecture
See [SECURITY.md](../SECURITY.md). Key points: hashed passwords, parameterized
queries, CSRF, rate-limited login, secure cookies, CSP and friends.

## Why this shape?
- **Separation of concerns** makes the code testable (services are tested
  without HTTP) and approachable for contributors.
- **Shared core** guarantees the CLI and web never drift apart.
- **App factory** enables clean testing config and multiple instances.
