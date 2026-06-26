## 2026-06-25 - [MDN Export Security Patching]
**Vulnerability:** Reverse tabnabbing (missing `rel="noopener noreferrer"`) and lack of a Content Security Policy (CSP).
**Learning:** In MDN-exported HTML, external links often appear in two places: static HTML and JSON-encoded `#hydration` script blocks. Both must be patched for full security coverage post-hydration.
**Prevention:** When auditing static site exports, search for escaped HTML attributes (e.g., `target=\"_blank\"`) in JSON payloads as they can manifest in the DOM after client-side hydration.
