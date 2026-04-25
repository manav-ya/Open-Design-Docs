# Sentinel Journal

## 2026-04-24 - Tabnabbing in MDN Export
**Vulnerability:** External links with `target="_blank"` were missing `rel="noopener noreferrer"`.
**Learning:** Exported static HTML (like MDN's) often contains links that were not secured during the build process, both in the static body and within client-side hydration blocks.
**Prevention:** Always audit external links in static exports and use surgical patching (regex/Python) to ensure all instances, including those in JSON/script blocks, are secured with `rel="noopener noreferrer"`.
