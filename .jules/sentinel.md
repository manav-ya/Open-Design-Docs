## 2026-04-28 - Secured external links in MDN export
**Vulnerability:** External links using `target="_blank"` were missing `rel="noopener noreferrer"` attributes, especially in the minified hydration script block.
**Learning:** Hydration blocks containing minified HTML as JSON strings will revert security fixes applied only to static HTML if they are not patched surgically.
**Prevention:** Always inspect and patch `#hydration` script blocks when securing links in MDN-based exports.
