## 2026-04-18 - Securing External Links in Minified MDN Exports
**Vulnerability:** Reverse tabnabbing via `target="_blank"` links missing `rel="noopener noreferrer"`.
**Learning:** In static MDN exports, external links can exist in both the static HTML and within a minified JSON `#hydration` block. Both must be secured to ensure complete protection, as the application state may re-render links from the JSON data.
**Prevention:** Always audit both static tags and hydration scripts for `target="_blank"`. Use precise byte-level or escaped-string replacements when dealing with minified JSON to avoid breaking the data structure.
