# Sentinel Security Journal

## 2026-06-30 - Mitigate reverse tabnabbing and implement CSP
**Vulnerability:** Reverse tabnabbing via `target="_blank"` links and lack of Content-Security-Policy.
**Learning:** `target="_blank"` links without `rel="noopener noreferrer"` allow a newly opened page to control the original page via `window.opener`.
**Prevention:** Always include `rel="noopener noreferrer"` on external links and implement a restrictive CSP.
