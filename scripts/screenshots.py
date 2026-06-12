"""Capture dashboard screenshots for the README using Playwright.

Usage (with the dev server running on http://127.0.0.1:5000):
    python -m scripts.screenshots

Outputs PNGs into docs/screenshots/.
"""

from __future__ import annotations

import os
from pathlib import Path

from playwright.sync_api import sync_playwright

BASE = os.environ.get("SCREENSHOT_BASE_URL", "http://127.0.0.1:5000")
USER = os.environ.get("ADMIN_USERNAME", "admin")
PASSWORD = os.environ.get("ADMIN_PASSWORD", "Admin@12345")
OUT = Path(__file__).resolve().parent.parent / "docs" / "screenshots"
OUT.mkdir(parents=True, exist_ok=True)

PAGES = [
    ("dashboard", "/"),
    ("patients", "/patients/"),
    ("medicines", "/medicines/"),
    ("billing", "/billing/"),
    ("customers", "/customers/"),
]


def _login(page) -> None:
    page.goto(f"{BASE}/login", wait_until="networkidle")
    page.fill("#username", USER)
    page.fill("#password", PASSWORD)
    page.click("[type=submit]")
    page.wait_for_load_state("networkidle")


def _shoot(page, name: str, path: str, theme: str) -> None:
    page.goto(f"{BASE}{path}", wait_until="networkidle")
    page.evaluate(
        "t => { document.documentElement.setAttribute('data-theme', t);"
        "localStorage.setItem('medstore-theme', t); }",
        theme,
    )
    page.wait_for_timeout(350)
    suffix = "" if theme == "light" else "-dark"
    page.screenshot(path=str(OUT / f"{name}{suffix}.png"), full_page=True)
    print(f"  ✓ {name}{suffix}.png")


def main() -> None:
    with sync_playwright() as p:
        browser = p.chromium.launch()

        # Desktop, light + dark
        ctx = browser.new_context(viewport={"width": 1366, "height": 900}, device_scale_factor=2)
        page = ctx.new_page()

        # Login page (light) before authenticating.
        page.goto(f"{BASE}/login", wait_until="networkidle")
        page.screenshot(path=str(OUT / "login.png"))
        print("  ✓ login.png")

        _login(page)
        for name, path in PAGES:
            _shoot(page, name, path, "light")
        _shoot(page, "dashboard", "/", "dark")
        _shoot(page, "medicines", "/medicines/", "dark")
        ctx.close()

        # Mobile dashboard
        mctx = browser.new_context(
            viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True
        )
        mpage = mctx.new_page()
        _login(mpage)
        mpage.goto(f"{BASE}/", wait_until="networkidle")
        mpage.wait_for_timeout(300)
        mpage.screenshot(path=str(OUT / "mobile.png"), full_page=True)
        print("  ✓ mobile.png")
        mctx.close()

        browser.close()
    print(f"\nSaved screenshots to {OUT}")


if __name__ == "__main__":
    main()
