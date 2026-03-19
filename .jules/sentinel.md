# Sentinel Security Journal
Architectural security patterns and vulnerability prevention notes.

## 2026-03-19 - Dual-Patching for Client-Side Hydration
**Vulnerability:** Tabnabbing through target="_blank" without rel="noopener noreferrer".
**Learning:** In MDN-exported sites, external links can exist both in the static HTML and within a JSON hydration block. Hydration can overwrite static HTML changes on the client side.
**Prevention:** Always patch both the static HTML and the corresponding entries in the #hydration JSON block to ensure security attributes persist after the page becomes interactive.
