# Sentinel Security Journal

## 2025-05-22 - Initial Security Audit
**Vulnerability:** Reverse Tabnabbing
**Learning:** External links with `target="_blank"` without `rel="noopener noreferrer"` can allow the opened page to redirect the original page.
**Prevention:** Always include `rel="noopener noreferrer"` for external links.

## 2025-05-22 - MDN Hydration Security
**Vulnerability:** Reverse Tabnabbing in Hydration JSON
**Learning:** In MDN-exported sites, links are often duplicated in a JSON hydration block. These must also be patched to ensure security.
**Prevention:** Use regex that targets both HTML and escaped JSON strings.
