/* MedStore — minimal progressive-enhancement JS (no framework). */
(function () {
  "use strict";

  // ---- Theme toggle (persisted, respects OS preference) ----
  const STORAGE_KEY = "medstore-theme";
  const root = document.documentElement;

  function applyTheme(theme) {
    root.setAttribute("data-theme", theme);
    const btn = document.getElementById("theme-toggle");
    if (btn) {
      btn.setAttribute("aria-label", theme === "dark" ? "Switch to light mode" : "Switch to dark mode");
      btn.dataset.theme = theme;
    }
  }

  const saved = localStorage.getItem(STORAGE_KEY);
  const prefersDark = window.matchMedia("(prefers-color-scheme: dark)").matches;
  applyTheme(saved || (prefersDark ? "dark" : "light"));

  document.addEventListener("click", function (e) {
    const toggle = e.target.closest("#theme-toggle");
    if (toggle) {
      const next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
      localStorage.setItem(STORAGE_KEY, next);
      applyTheme(next);
    }

    // ---- Dismiss flash messages ----
    const close = e.target.closest("[data-dismiss]");
    if (close) close.closest(".flash")?.remove();

    // ---- Mobile sidebar ----
    if (e.target.closest("#menu-toggle")) toggleSidebar(true);
    if (e.target.closest(".sidebar-backdrop")) toggleSidebar(false);
  });

  function toggleSidebar(open) {
    document.querySelector(".sidebar")?.classList.toggle("open", open);
    document.querySelector(".sidebar-backdrop")?.classList.toggle("show", open);
  }

  // ---- Confirm destructive actions ----
  document.addEventListener("submit", function (e) {
    const form = e.target;
    if (form.matches("[data-confirm]") && !window.confirm(form.dataset.confirm)) {
      e.preventDefault();
    }
  });

  // ---- Auto-dismiss flashes after 6s ----
  setTimeout(function () {
    document.querySelectorAll(".flash").forEach(function (f) {
      f.style.transition = "opacity .4s";
      f.style.opacity = "0";
      setTimeout(() => f.remove(), 400);
    });
  }, 6000);
})();
