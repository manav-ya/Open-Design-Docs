## 2026-06-18 - Missing rel="noopener noreferrer" on target="_blank" links
**Vulnerability:** Some external links using `target="_blank"` were missing `rel="noopener noreferrer"`, making the application vulnerable to reverse tabnabbing.
**Learning:** In minified MDN exports, some links may exist both in the static HTML and as escaped strings within a JSON hydration block. Both locations must be patched to ensure the vulnerability is fully mitigated post-hydration.
**Prevention:** When patching static exports, always scan for both literal and escaped HTML patterns to ensure consistency across the entire document.
