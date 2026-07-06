# Sentinel Security Journal

## 2026-06-30 - Mitigate Reverse Tabnabbing
**Vulnerability:** Reverse Tabnabbing (OWASP A01:2021) where `target="_blank"` links without `rel="noopener noreferrer"` allow a newly opened page to access the original page's `window.opener` object.
**Learning:** Static MDN exports often contain a mix of links with and without the necessary security attributes, requiring automated idempotent patching of both the HTML and the hydration JSON block.
**Prevention:** Use a consistent linting or build-time script to ensure `rel="noopener noreferrer"` is present on all `target="_blank"` links.
