## 2026-05-05 - [Link security improvement]
**Vulnerability:** External links using `target="_blank"` without `rel="noopener noreferrer"` can allow the opened page to access the original page's `window.opener` object, potentially leading to phishing or malicious redirection.
**Learning:** In minified files, these links can exist both in static HTML and inside JSON-encoded script blocks (like MDN's `#hydration` block). Both locations must be patched.
**Prevention:** Always verify all occurrences of `target="_blank"` in the codebase, including those inside script tags or minified content, and ensure they are paired with `rel="noopener noreferrer"`.
