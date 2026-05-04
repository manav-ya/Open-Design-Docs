## 2026-05-03 - [Security improvement] Persistent Noopener/Noreferrer in Hydrated MDN Exports
**Vulnerability:** Tabnabbing risk on external links using `target="_blank"`.
**Learning:** In MDN-exported sites using client-side hydration, applying security attributes like `rel="noopener noreferrer"` only to static HTML is insufficient. The `#hydration` JSON block contains the initial state for the client-side app; if this block is not also patched, the browser will revert the security fix upon hydration.
**Prevention:** Always patch both the static HTML and the corresponding serialized JSON in the `#hydration` script tag to ensure security enhancements persist across the full lifecycle of the application.
