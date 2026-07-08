# Sentinel Security Journal

## 2026-06-30 - Fix Reverse Tabnabbing and Implement CSP
**Vulnerability:** Multiple links with `target="_blank"` were missing `rel="noopener noreferrer"`, including those within escaped JSON hydration blocks. Additionally, the site lacked a Content Security Policy (CSP).
**Learning:** In MDN exports, client-side hydration can re-introduce vulnerabilities if the escaped JSON data isn't also patched.
**Prevention:** Always audit both static HTML and hydration blocks for security attributes. Use a restrictive CSP to mitigate XSS.
