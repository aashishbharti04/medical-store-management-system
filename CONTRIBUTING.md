# Contributing to MedStore

First off, thank you for taking the time to contribute! 🎉 This project welcomes
contributions of all kinds — bug reports, features, docs, and tests.

## Table of Contents
- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Workflow](#development-workflow)
- [Coding Standards](#coding-standards)
- [Commit Messages](#commit-messages)
- [Pull Requests](#pull-requests)
- [Reporting Bugs](#reporting-bugs)

## Code of Conduct
This project and everyone participating in it is governed by our
[Code of Conduct](CODE_OF_CONDUCT.md). By participating, you are expected to
uphold it.

## Getting Started

```bash
git clone https://github.com/aashishbharti04/medical-store-management-system.git
cd medical-store-management-system
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
cp .env.example .env
python -m scripts.seed
python run.py
```

See [docs/DEVELOPMENT.md](docs/DEVELOPMENT.md) for a full setup guide.

## Development Workflow

1. **Fork** the repository and create a feature branch:
   ```bash
   git checkout -b feat/short-description
   ```
2. Make your changes with clear, focused commits.
3. **Run the checks locally** before pushing:
   ```bash
   pytest
   ruff check .
   black --check .
   ```
4. Push and open a Pull Request against `main`.

## Coding Standards

- **Python 3.10+**, formatted with **black** (line length 100).
- Lint clean with **ruff** (`ruff check .`).
- Keep business logic in `medstore/services.py` so it stays shared between the
  web and CLI layers.
- All database access goes through SQLAlchemy / the service layer — **never**
  build SQL by string concatenation.
- Add or update tests in `tests/` for any behavioural change.
- Add type hints to new functions where practical.

## Commit Messages

We loosely follow [Conventional Commits](https://www.conventionalcommits.org/):

```
feat: add medicine stock alerts
fix: prevent overselling in billing
docs: clarify MySQL configuration
test: cover open-redirect guard
chore: bump dependencies
```

## Pull Requests

- Fill out the PR template.
- Link any related issue (`Closes #123`).
- Ensure CI is green.
- Keep PRs focused; smaller is easier to review.

## Reporting Bugs

Use the [Bug Report template](.github/ISSUE_TEMPLATE/bug_report.md) and include
steps to reproduce, expected vs. actual behaviour, and your environment.

---

Thanks again — happy hacking! 💊
