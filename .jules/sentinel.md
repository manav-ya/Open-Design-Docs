## 2026-06-18 - [Add rel="noopener noreferrer" to external links]
**Vulnerability:** External links using `target="_blank"` without `rel="noopener noreferrer"` are vulnerable to reverse tabnabbing, where the opened page can control the original page via `window.opener`.
**Learning:** In minified MDN exports, external links can appear both in static HTML and within JSON-encoded hydration blocks, requiring different escaping for the `rel` attribute.
**Prevention:** Always verify all occurrences of `target="_blank"`, including those in script blocks, and ensure they have the appropriate `rel` attribute.
