## 2026-05-13 - Secure target="_blank" links in JSON-encoded HTML
**Vulnerability:** External links with `target="_blank"` without `rel="noopener noreferrer"` can allow the linked page to access the original page's `window.opener` object, posing a security risk (tabnabbing).
**Learning:** In minified exports with hydration blocks, these links may exist as JSON-encoded strings within script tags, requiring specialized patching that accounts for escaped characters (e.g., `target=\"_blank\"`).
**Prevention:** Scan both static HTML and data-bound content for `target="_blank"` and ensure security attributes are applied to all occurrences.
