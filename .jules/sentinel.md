## 2026-04-20 - Secured external links in MDN export
**Vulnerability:** Reverse tabnabbing (missing rel="noopener noreferrer" on target="_blank" links).
**Learning:** Even in static HTML exports or minified JSON hydration blocks, external links must be secured to prevent performance and security issues (tabnabbing).
**Prevention:** Always use target="_blank" with rel="noopener noreferrer" for all external links.
