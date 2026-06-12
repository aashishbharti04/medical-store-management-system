# Development Setup

## Prerequisites
- Python **3.10+**
- Git
- (Optional) MySQL for the non-default backend

## 1. Clone & create a virtual environment

```bash
git clone https://github.com/aashishbharti04/medical-store-management-system.git
cd medical-store-management-system

python -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
```

## 2. Install dependencies

```bash
pip install -r requirements-dev.txt   # runtime + test/lint/format tools
```

## 3. Configure environment

```bash
cp .env.example .env
python -c "import secrets; print('SECRET_KEY=' + secrets.token_hex(32))"   # paste into .env
```
Set `ADMIN_PASSWORD` to something you'll remember.

## 4. Seed the database

```bash
python -m scripts.seed
```
This creates the tables, an admin user, and a demo medicine catalogue in a local
SQLite file at `instance/medstore.db`.

## 5. Run

```bash
python run.py                 # web dashboard → http://127.0.0.1:5000
python -m medstore.cli        # console interface
```

## Quality checks

```bash
pytest                        # tests
pytest --cov=medstore         # tests + coverage
ruff check .                  # lint
ruff check . --fix            # autofix lint issues
black .                       # format
mypy medstore                 # type-check (optional)
```

## Regenerate screenshots

With the dev server running:
```bash
python -m scripts.screenshots   # writes to docs/screenshots/
```

## Using MySQL instead of SQLite

1. Create a database, e.g. `medical_store`.
2. Set in `.env`:
   ```
   DATABASE_URL=mysql+pymysql://root:yourpassword@localhost:3306/medical_store
   ```
3. `python -m scripts.seed && python run.py`

## Project tips
- Keep new business logic in `medstore/services.py`.
- Add tests under `tests/` for any behavioural change.
- Run `ruff` + `black` before committing — CI enforces both.
- The app factory (`create_app`) accepts a config name: `create_app("testing")`.
