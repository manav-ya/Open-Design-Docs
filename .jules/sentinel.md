# Sentinel Security Journal

## 2026-06-30 - Mitigate reverse tabnabbing in MDN export
**Vulnerability:** Reverse tabnabbing (OWASP A01:2021) via `target="_blank"` links missing `rel="noopener noreferrer"`.
**Learning:** MDN exports may contain external links with `target="_blank"` but without proper `rel` attributes, especially in the #hydration script block where they are escaped.
**Prevention:** Always ensure `rel="noopener noreferrer"` is present on all links with `target="_blank"`, including those within JSON-encoded hydration scripts.
