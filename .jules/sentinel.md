## 2026-06-25 - Combined Security and Accessibility Audit

**Vulnerability:** Reverse tabnabbing (OWASP A01:2021) via target="_blank" links without rel="noopener noreferrer", and missing Content Security Policy (CSP).

**Learning:** MDN exports often contain minified HTML with JSON-encoded hydration blocks that also contain vulnerable link patterns. Surgical attribute injection must account for both literal and escaped strings.

**Prevention:** Always use rel="noopener noreferrer" for external links and implement a restrictive CSP to mitigate XSS and injection attacks.
Audit complete. Verified all security and accessibility improvements in index.html.
