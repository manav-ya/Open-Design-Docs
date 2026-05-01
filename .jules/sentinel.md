## 2026-05-01 - Securing Links in Hydrated Minified HTML
**Vulnerability:** External links using `target="_blank"` without `rel="noopener noreferrer"` were found in both static HTML and a `#hydration` JSON script block.
**Learning:** In minified exports that use client-side hydration (like this MDN-based UI), patching only the static HTML is insufficient as the hydration process can overwrite the DOM with insecure links from a JSON payload.
**Prevention:** Audit script blocks for escaped HTML/JSON strings (e.g., `target=\\"_blank\\"`) and apply security attributes consistently across both static and dynamic content sources.
