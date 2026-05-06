## 2026-05-06 - [Security Enhancement] Reverse Tabnabbing Protection
**Vulnerability:** External links with target="_blank" without rel="noopener noreferrer" can allow the linked page to gain partial access to the original page via window.opener.
**Learning:** In minified files, both static HTML and JSON hydration blocks must be patched to ensure the security fix persists after client-side hydration.
**Prevention:** Always include rel="noopener noreferrer" when using target="_blank".
