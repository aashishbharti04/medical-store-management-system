# Deployment Guide

MedStore is a standard WSGI Flask application. Below are production-ready
patterns. **Never** run the Flask dev server (`python run.py`) in production.

## 1. Environment

Set these (via your platform's secret manager or a `.env` not committed to git):

```bash
FLASK_ENV=production
SECRET_KEY=<64-char random hex>          # python -c "import secrets; print(secrets.token_hex(32))"
SESSION_COOKIE_SECURE=true               # requires HTTPS
DATABASE_URL=mysql+pymysql://user:pass@host:3306/medical_store
ADMIN_USERNAME=admin
ADMIN_PASSWORD=<strong password>
```

## 2. Install & initialise

```bash
pip install -r requirements.txt gunicorn
python -m scripts.seed       # one-time: tables + admin user
```

## 3. Run with Gunicorn

```bash
gunicorn "medstore:create_app()" \
  --bind 0.0.0.0:8000 \
  --workers 3 \
  --timeout 60 \
  --access-logfile - \
  --error-logfile -
```

On Windows, use **waitress** instead:
```bash
pip install waitress
waitress-serve --listen=0.0.0.0:8000 --call medstore:create_app
```

## 4. Reverse proxy (nginx)

```nginx
server {
    listen 443 ssl;
    server_name medstore.example.com;

    ssl_certificate     /etc/letsencrypt/live/medstore.example.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/medstore.example.com/privkey.pem;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

## 5. Docker (optional)

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt gunicorn
COPY . .
ENV FLASK_ENV=production
EXPOSE 8000
CMD ["gunicorn", "medstore:create_app()", "--bind", "0.0.0.0:8000", "--workers", "3"]
```

```bash
docker build -t medstore .
docker run -p 8000:8000 --env-file .env medstore
```

## 6. Platform notes
- **Render / Railway / Fly.io:** set the start command to the Gunicorn line
  above and configure env vars in the dashboard. Add a managed MySQL/Postgres
  instance and point `DATABASE_URL` at it.
- **PythonAnywhere:** use the WSGI config to import `create_app` from `medstore`.

## 7. Post-deploy checklist
- [ ] HTTPS enforced, `SESSION_COOKIE_SECURE=true`.
- [ ] Strong `SECRET_KEY` set and not in source control.
- [ ] Database backups configured.
- [ ] Admin password rotated from the seed default.
- [ ] Dependencies up to date.
- [ ] Health check hits `/login` (returns 200).
