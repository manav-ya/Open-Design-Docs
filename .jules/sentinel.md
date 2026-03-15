## 2026-03-15 - [Tabnabbing prevention in MDN exports]
**Vulnerability:** External links with `target="_blank"` lacked `rel="noopener noreferrer"`, making them vulnerable to tabnabbing (reverse tabnabbing).
**Learning:** In MDN-exported sites, links must be patched in both the static HTML and the JSON-encoded `#hydration` script block to ensure the fix persists after client-side hydration.
**Prevention:** Always verify both static and escaped HTML contexts when securing external links in this architecture.
