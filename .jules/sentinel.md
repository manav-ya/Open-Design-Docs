# Sentinel Journal

## Mission: Combined Sentinel & Palette Mission (2026-06-10)

### Critical Security Vulnerabilities & Prevention Strategies
- **Reverse Tabnabbing**: Links using `target="_blank"` without `rel="noopener noreferrer"` can allow the linked page to redirect the original page to a malicious URL via `window.opener`.
- **Prevention**: Always include `rel="noopener noreferrer"` for external links or links that open in a new tab.

### Audit findings
- Scanned `index.html` for `target="_blank"`.
- Found several instances missing `rel="noopener noreferrer"`.
