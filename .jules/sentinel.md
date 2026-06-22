## 2026-06-22 - Reverse Tabnabbing Mitigation in MDN Exports

**Vulnerability:** MDN exports contain numerous links with `target="_blank"` both in static HTML and within JSON-encoded hydration blocks, creating a risk of reverse tabnabbing (OWASP A01:2021).

**Learning:** Patching minified HTML with JSON blocks requires handling both literal and escaped HTML attributes (e.g., `target=\\"_blank\\"`). Using specific Python regex patterns ensures coverage without structural corruption.

**Prevention:** Always verify the presence of `rel="noopener noreferrer"` on all external links, including those hydrated from script blocks, and document the mitigation with a strategic security comment.
