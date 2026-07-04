# Sentinel Security Journal

## 2026-06-30 - Reverse Tabnabbing Mitigation
**Vulnerability:** External links using `target="_blank"` without `rel="noopener noreferrer"` were found in the MDN export. This allows the destination page to control the original page via `window.opener`, a vulnerability known as reverse tabnabbing.
**Learning:** In minified MDN exports, external links appear both in the static HTML and within a JSON hydration block (escaped). Mitigation must address both literal and escaped attributes to be effective after the page hydrates.
**Prevention:** Ensure all `target="_blank"` links are paired with `rel="noopener noreferrer"`. For static exports, use an idempotent patching script to audit and fix these attributes across both HTML and script/JSON segments.
