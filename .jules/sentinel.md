# Sentinel Security Journal

## 2026-06-25 - Content Security Policy Implementation, **Vulnerability:** Absence of Content Security Policy (CSP) headers or meta tags increases risk of XSS and data injection attacks., **Learning:** In static MDN exports where server headers cannot be set, a meta tag is a viable client-side mitigation., **Prevention:** Always include a restrictive CSP in the head of index.html for static site exports.

## 2026-06-25 - Reverse Tabnabbing Mitigation, **Vulnerability:** Links using target="_blank" without rel="noopener noreferrer" allow potential malicious takeover of the parent page., **Learning:** MDN exports may contain these links in both static HTML and JSON-encoded hydration blocks., **Prevention:** Audit all external links and ensure rel="noopener noreferrer" is present, including those inside script tags.
