## 2026-06-25 - Mitigate reverse tabnabbing in index.html
**Vulnerability:** Reverse tabnabbing via `target="_blank"` links lacking `rel="noopener noreferrer"`.
**Learning:** In minified MDN exports, external links can exist both in static HTML and within JSON-encoded hydration scripts. Both must be patched to ensure the vulnerability is fully mitigated after client-side hydration.
**Prevention:** Always include `rel="noopener noreferrer"` for any link using `target="_blank"`. When dealing with hydrated content, verify the security of links within the hydration payload.
