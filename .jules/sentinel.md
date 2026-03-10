## 2026-03-10 - Securing External Links in MDN Exports
**Vulnerability:** Tabnabbing via `target="_blank"` links lacking `rel="noopener noreferrer"`.
**Learning:** In MDN-exported sites, fixing this only in the static HTML is insufficient because the `#hydration` JSON block contains encoded duplicates of the content. If the JSON is not also patched, client-side hydration will revert the security fixes.
**Prevention:** Always use automated scripts to patch both the static HTML tags and the escaped HTML strings within the `#hydration` script tag.
