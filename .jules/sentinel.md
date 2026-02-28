## 2026-02-28 - Reverse Tabnabbing Vulnerability in MDN Export
**Vulnerability:** External links with `target="_blank"` lacked `rel="noopener noreferrer"`.
**Learning:** In MDN-exported sites, links are often duplicated in the static HTML and the JSON hydration block. If both aren't patched, client-side hydration can re-introduce the vulnerability or cause inconsistencies.
**Prevention:** Always use regex or automated patching to target both static markup and JSON-encoded strings. Verify with `grep` across the entire file.
