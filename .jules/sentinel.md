# Sentinel Security Journal

## 2026-06-30 - Security Audit of MDN Export
**Vulnerability:** Missing Content Security Policy (CSP) and vulnerability to reverse tabnabbing via target="_blank" links without rel="noopener noreferrer".
**Learning:** Exported MDN pages often lack modern security headers and attributes since they are static snapshots.
**Prevention:** Always include a restrictive CSP meta tag and ensure external links use safe attributes.
