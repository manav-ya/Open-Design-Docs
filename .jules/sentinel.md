# Sentinel Security Journal

## 2026-06-30 - Reverse Tabnabbing Mitigation and CSP Implementation
**Vulnerability:** Links with `target="_blank"` without `rel="noopener noreferrer"` (Reverse Tabnabbing) and missing Content-Security-Policy.
**Learning:** MDN exports contain external links in both static HTML and JSON-encoded hydration scripts that lack proper security attributes.
**Prevention:** Automatically audit and patch `target="_blank"` links with `rel="noopener noreferrer"` and enforce a restrictive CSP via meta tags when server-side headers are unavailable.
