## 2026-06-22 - [Secure Link Handling in MDN Exports]
**Vulnerability:** Reverse tabnabbing via `target="_blank"` links.
**Learning:** In MDN-style exports, external links may exist in both static HTML and within a JSON-encoded `#hydration` script block. Both must be patched to ensure consistency after the page is hydrated by client-side JavaScript.
**Prevention:** Always verify and patch both literal `<a>` tags and escaped HTML strings within the `#hydration` script when performing security enhancements on the DOM.
