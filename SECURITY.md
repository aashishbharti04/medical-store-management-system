# Security Policy

## Supported Versions

| Version | Supported |
| ------- | --------- |
| 1.0.x   | ✅        |

## Reporting a Vulnerability

We take security seriously. If you discover a vulnerability, **please do not
open a public issue.**

Instead, email **aashish@marketdoctorsonline.com** with:

- A description of the vulnerability and its impact.
- Steps to reproduce (proof-of-concept if possible).
- Affected version / commit.

You can expect an acknowledgement within **72 hours** and a remediation plan
once the report is triaged. Please allow reasonable time for a fix before any
public disclosure.

## Security Measures in This Project

This application implements the following safeguards:

- **Parameterized queries** via SQLAlchemy — no string-concatenated SQL.
- **Password hashing** with `werkzeug.security` (PBKDF2). Plaintext is never stored.
- **CSRF protection** on all state-changing forms (Flask-WTF).
- **Rate limiting** on the login endpoint (Flask-Limiter) to deter brute force.
- **Secure session cookies**: `HttpOnly`, `SameSite=Lax`, and `Secure` in production.
- **HTTP security headers**: Content-Security-Policy, X-Frame-Options, X-Content-Type-Options,
  Referrer-Policy, Permissions-Policy.
- **Server-side input validation** (WTForms) on every form.
- **Open-redirect protection** on post-login navigation.
- **Secrets via environment variables** — never committed to source.

## Hardening Checklist for Deployment

- [ ] Set a strong, unique `SECRET_KEY`.
- [ ] Set `FLASK_ENV=production` and `SESSION_COOKIE_SECURE=true`.
- [ ] Serve exclusively over HTTPS (TLS).
- [ ] Use a managed database with least-privilege credentials.
- [ ] Keep dependencies patched (`pip install -U -r requirements.txt`).
- [ ] Run behind a hardened reverse proxy (nginx/Caddy) with sane timeouts.
