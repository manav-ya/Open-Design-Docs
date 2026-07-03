## 2026-06-30 - Combined Sentinel audit of index.html

**Vulnerability:** Missing Content-Security-Policy and rel="noopener noreferrer" on target="_blank" links (Reverse Tabnabbing).
**Learning:** MDN exports often lack client-side security headers and secure link attributes by default.
**Prevention:** Always include a restrictive CSP and use rel="noopener noreferrer" for all external links opening in new tabs.
