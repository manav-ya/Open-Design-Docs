## 2026-06-25 - Reverse Tabnabbing Mitigation and CSP Implementation
**Vulnerability:** Reverse tabnabbing via `target="_blank"` links without `rel="noopener noreferrer"`.
**Learning:** MDN exports often contain a `#hydration` script block with escaped HTML strings that also manifest the same vulnerabilities as the static HTML once the page is hydrated.
**Prevention:** Always audit both static HTML and JSON-encoded script content for insecure link patterns. Implement a restrictive CSP as an additional layer of defense.
