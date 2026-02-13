# Sentinel Security Journal

## 2026-02-13 - Fix Tabnabbing in MDN Exports
**Vulnerability:** Links with `target="_blank"` missing `rel="noopener noreferrer"` in both static HTML and hydration JSON.
**Learning:** In MDN-exported sites, security fixes must be applied to both the static HTML tags and the escaped HTML within the hydration JSON block to prevent the vulnerability from being reintroduced during client-side hydration.
**Prevention:** Use a script to sweep for both `target="_blank"` and `target=\"_blank\"` and ensure they are accompanied by the appropriate `rel` attribute.
