## 2026-06-30 - Sentinel Security Audit
**Vulnerability:** Reverse tabnabbing (OWASP A01:2021) and lack of Content Security Policy.
**Learning:** MDN exports often contain links with `target="_blank"` without `rel="noopener noreferrer"`, making them vulnerable to tabnabbing. A restrictive CSP helps mitigate XSS and other injection attacks.
**Prevention:** Use `rel="noopener noreferrer"` for all external links opening in new tabs and implement a restrictive CSP.
