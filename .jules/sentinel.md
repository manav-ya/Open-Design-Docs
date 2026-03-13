## 2024-05-15 - [Tabnabbing Protection in Hydrated MDN Exports]
**Vulnerability:** Reverse tabnabbing via `target="_blank"` without `rel="noopener noreferrer"`.
**Learning:** In MDN-exported sites, security fixes for external links must be applied to both the static HTML markup and the escaped HTML strings within the `#hydration` JSON block to ensure consistency after client-side hydration.
**Prevention:** Always audit and patch both the template/static markup and the hydration data block when hardening external links in this architecture.
