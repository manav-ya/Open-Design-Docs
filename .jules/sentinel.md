# Sentinel Security Journal

The Sentinel mission focuses on identifying and fixing security vulnerabilities in the codebase, following the four pillars: Security is everyone's responsibility, Defense in depth, Fail securely, and Trust nothing, verify everything.

## 2026-03-29 - External Link Security
**Vulnerability:** Tabnabbing on external links with target="_blank" without rel="noopener noreferrer".
**Learning:** In MDN exports, external links can exist both in static HTML and within a JSON hydration block. Both must be secured to maintain consistency after client-side hydration.
**Prevention:** Use a comprehensive search-and-replace that targets both static and escaped versions of target="_blank" in HTML and script tags.
