# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-06-12

The first professional, open-source release — a full re-architecture of the
original Class XII console project.

### Added
- **Flask web dashboard** with responsive light/dark themes, loading/empty/error
  states and accessible navigation.
- **Modernised CLI** (`medstore/cli.py`) preserving the original menu workflow.
- Shared **service layer** (`services.py`) backing both web and CLI.
- **SQLAlchemy models** consolidating patients, customers, medicines, employees,
  bills and users into one coherent schema.
- **SQLite by default**, MySQL via `DATABASE_URL`.
- Authentication with **hashed passwords**, session login, **rate limiting** and
  an open-redirect guard.
- **CSRF protection**, secure cookie flags and HTTP **security headers** (CSP,
  X-Frame-Options, nosniff, Referrer-Policy, Permissions-Policy).
- **WTForms** server-side validation on every form.
- Tax-inclusive **billing** with automatic stock decrement and oversell guard.
- **pytest** test suite (auth, services, security).
- **GitHub Actions** CI: lint (ruff), format check (black), tests.
- Project documentation: architecture, folder structure, API, deployment, dev setup.
- Open-source scaffolding: README, LICENSE (MIT), CONTRIBUTING, CODE_OF_CONDUCT,
  SECURITY, issue & PR templates.
- Seed and screenshot scripts.

### Changed
- Replaced raw string-concatenated SQL with parameterized ORM queries.
- Replaced plaintext password storage/comparison with salted hashes.
- Moved hard-coded database credentials into environment variables.

### Fixed
- `NameError` crash in the legacy `MAIN.py` login flow (undefined cursor).
- Crashes on non-numeric input and missing-user lookups in the console flow.

### Security
- Eliminated SQL injection across all queries.
- Removed committed database passwords from source.

### Preserved
- Original source files archived under `legacy/` for reference and provenance.

[1.0.0]: https://github.com/aashishbharti04/medical-store-management-system/releases/tag/v1.0.0
