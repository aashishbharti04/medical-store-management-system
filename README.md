<div align="center">

# 💊 MedStore — Medical Store Management System

**A secure, production-ready medical store management system with a modern Flask web dashboard and a CLI — for managing patients, customers, medicines, billing and staff.**

[![CI](https://github.com/aashishbharti04/medical-store-management-system/actions/workflows/ci.yml/badge.svg)](https://github.com/aashishbharti04/medical-store-management-system/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

</div>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Screenshots](#-screenshots)
- [Tech Stack](#-tech-stack)
- [Installation](#-installation)
- [Usage](#-usage)
- [Configuration](#-configuration)
- [Deployment](#-deployment)
- [Project Structure](#-project-structure)
- [Documentation](#-documentation)
- [Contributing](#-contributing)
- [FAQ](#-faq)
- [License](#-license)
- [Contact](#-contact)

---

## 🩺 Overview

MedStore began life as a Class XII computer-science project — a single-file Python console program backed by MySQL. This repository is a **professional, open-source re-architecture** of that project that keeps every original feature while fixing its critical weaknesses (SQL injection, plaintext passwords, hard-coded credentials) and adding a modern web dashboard.

It ships in **two flavours that share one secure core**:

- 🖥️ **Web dashboard** — a responsive Flask app with light/dark themes, server-side validation, CSRF protection and rate-limited login.
- ⌨️ **CLI** — the original menu-driven console workflow, modernised and secured.

> **Zero-config by default:** runs on a local SQLite database out of the box. Point `DATABASE_URL` at MySQL to use the original backend in production.

---

## ✨ Features

| Domain | What you can do |
| --- | --- |
| 🔐 **Authentication** | Hashed passwords, session login, rate-limited brute-force protection, open-redirect guard |
| 🧑‍🤝‍🧑 **Patients** | Add, search, view and delete patient records |
| 👥 **Customers** | Manage customer accounts with balances |
| 💊 **Medicines** | Catalogue with code, GST/SGST, unit cost and live stock |
| 🧾 **Billing** | Create bills with tax-inclusive totals; stock auto-decrements; overselling blocked |
| 💼 **Employees** | Staff & salary records |
| 📊 **Dashboard** | At-a-glance metrics and recent activity |

**Engineering highlights**

- ✅ Parameterized queries everywhere (no SQL injection)
- ✅ Hashed passwords (`werkzeug.security`)
- ✅ CSRF protection + secure cookie flags + security headers (CSP, X-Frame-Options, nosniff)
- ✅ Server-side input validation (WTForms)
- ✅ Light **and** dark mode, fully responsive (mobile / tablet / desktop)
- ✅ Loading, empty and error states; accessible (skip links, focus rings, reduced-motion)
- ✅ Test suite (pytest) + linting (ruff) + formatting (black) + CI (GitHub Actions)

---

## 📸 Screenshots

| Dashboard (Light) | Dashboard (Dark) |
| --- | --- |
| ![Dashboard light](docs/screenshots/dashboard.png) | ![Dashboard dark](docs/screenshots/dashboard-dark.png) |

| Medicines Catalogue | Billing |
| --- | --- |
| ![Medicines](docs/screenshots/medicines.png) | ![Billing](docs/screenshots/billing.png) |

| Login | Mobile |
| --- | --- |
| ![Login](docs/screenshots/login.png) | <img src="docs/screenshots/mobile.png" width="280" alt="Mobile dashboard" /> |

> Regenerate these anytime with `python -m scripts.screenshots` (dev server running).

---

## 🛠 Tech Stack

- **Backend:** Python 3.10+, Flask, SQLAlchemy
- **Auth & security:** Flask-Login, Flask-WTF (CSRF), Flask-Limiter, Werkzeug hashing
- **Database:** SQLite (default) · MySQL (via `DATABASE_URL`)
- **Frontend:** Jinja2 templates, hand-rolled CSS design system (no build step), vanilla JS
- **Tooling:** pytest, ruff, black, mypy, GitHub Actions

---

## 🚀 Installation

### Prerequisites
- Python **3.10+**
- (Optional) MySQL, only if you want the MySQL backend

### Steps

```bash
# 1. Clone
git clone https://github.com/aashishbharti04/medical-store-management-system.git
cd medical-store-management-system

# 2. Create & activate a virtual environment
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment
cp .env.example .env        # then edit SECRET_KEY and ADMIN_PASSWORD

# 5. Seed an admin user + demo data
python -m scripts.seed

# 6. Run the web dashboard
python run.py
```

Open **http://127.0.0.1:5000** and sign in with the `ADMIN_USERNAME` / `ADMIN_PASSWORD` from your `.env`.

---

## 📖 Usage

### Web dashboard
```bash
python run.py
```
Navigate the sidebar to manage Patients, Customers, Medicines, Billing and Employees. Toggle light/dark with the ☀ button in the top bar.

### CLI (the modernised console app)
```bash
python -m medstore.cli
```
A menu-driven flow that mirrors the original project: **Login → Patients / Salary / Customers / Medicines / Billing**, but with hashed credentials and validated input.

### Tests & quality
```bash
pytest                 # run the test suite
ruff check .           # lint
black --check .        # formatting
```

---

## ⚙️ Configuration

All configuration is environment-driven (see [`.env.example`](.env.example)):

| Variable | Default | Description |
| --- | --- | --- |
| `FLASK_ENV` | `development` | `development` \| `testing` \| `production` |
| `SECRET_KEY` | random | Signs sessions & CSRF tokens — **set a strong value in production** |
| `DATABASE_URL` | SQLite file | e.g. `mysql+pymysql://root:pass@localhost/medical_store` |
| `ADMIN_USERNAME` | `admin` | Seeded admin username |
| `ADMIN_PASSWORD` | — | Seeded admin password |
| `SESSION_COOKIE_SECURE` | `false` | Set `true` behind HTTPS |
| `HOST` / `PORT` | `127.0.0.1` / `5000` | Dev server bind address |

Generate a strong secret:
```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

---

## 🌐 Deployment

For production, run behind a WSGI server and a reverse proxy. Full guide in **[docs/DEPLOYMENT.md](docs/DEPLOYMENT.md)**.

```bash
pip install gunicorn
gunicorn "medstore:create_app()" --bind 0.0.0.0:8000 --workers 3
```

Set at minimum: `FLASK_ENV=production`, a strong `SECRET_KEY`, `SESSION_COOKIE_SECURE=true`, and a real `DATABASE_URL`.

---

## 🗂 Project Structure

```
medical-store-management-system/
├── medstore/               # Application package
│   ├── __init__.py         # App factory + security headers + error handlers
│   ├── config.py           # Environment-driven config
│   ├── extensions.py       # Flask extension singletons
│   ├── models.py           # SQLAlchemy models
│   ├── services.py         # Business logic (shared by web + CLI)
│   ├── forms.py            # WTForms validation
│   ├── cli.py              # Modernised console app
│   ├── blueprints/         # Feature route modules
│   ├── templates/          # Jinja2 templates (+ reusable components)
│   └── static/             # CSS design system, JS, images
├── scripts/                # seed.py, screenshots.py
├── tests/                  # pytest suite
├── docs/                   # Architecture, deployment, dev guides + screenshots
├── legacy/                 # Original project files, preserved for reference
├── run.py                  # Web dev entry point
└── requirements*.txt
```

Detailed breakdown: **[docs/FOLDER_STRUCTURE.md](docs/FOLDER_STRUCTURE.md)**.

---

## 📚 Documentation

- 🏛 [Architecture](docs/ARCHITECTURE.md)
- 🗂 [Folder Structure](docs/FOLDER_STRUCTURE.md)
- 🔌 [API / Routes](docs/API.md)
- 🚀 [Deployment](docs/DEPLOYMENT.md)
- 🧑‍💻 [Development Setup](docs/DEVELOPMENT.md)

---

## 🤝 Contributing

Contributions are welcome! Please read **[CONTRIBUTING.md](CONTRIBUTING.md)** and our **[Code of Conduct](CODE_OF_CONDUCT.md)**. Good first steps:

1. Fork → branch → commit → open a Pull Request.
2. Run `pytest` and `ruff check .` before pushing.
3. Use the provided issue and PR templates.

---

## ❓ FAQ

<details>
<summary><strong>Do I need MySQL to run this?</strong></summary>

No. It defaults to a local SQLite database with zero setup. Set `DATABASE_URL` only if you want MySQL.
</details>

<details>
<summary><strong>Where did the original console project go?</strong></summary>

It's preserved under <code>legacy/</code> for reference. The modern, secure CLI lives in <code>medstore/cli.py</code>.
</details>

<details>
<summary><strong>How do I create more users?</strong></summary>

Use the seed script env vars, or in a Python shell: <code>from medstore.services import create_user</code> within an app context.
</details>

<details>
<summary><strong>Is this production-ready?</strong></summary>

The codebase follows security and architecture best practices. As with any app, review the deployment guide, set strong secrets, enable HTTPS, and use a managed database before going live.
</details>

---

## 📄 License

Distributed under the **MIT License**. See [LICENSE](LICENSE) for details.

> This project is open source and available for **educational, learning and community contributions**.

---

## 📬 Contact

**Aashish Bharti** — aashish@marketdoctorsonline.com

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?logo=linkedin&logoColor=white)](https://in.linkedin.com/in/aashana1012)
[![GitHub](https://img.shields.io/badge/GitHub-181717?logo=github&logoColor=white)](https://github.com/aashishbharti04)
[![YouTube](https://img.shields.io/badge/YouTube-FF0000?logo=youtube&logoColor=white)](https://www.youtube.com/@CodeWithAsur)
[![Instagram](https://img.shields.io/badge/Instagram-E4405F?logo=instagram&logoColor=white)](https://www.instagram.com/asurwave1012?igsh=ZDBlY2NtczJ5cmMw)

<div align="center">

© 2026 MedStore. All rights reserved. · Built with ❤️ for the open-source community.

</div>
