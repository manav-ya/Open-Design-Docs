## 2026-05-03 - [Security Improvement] Add security attributes to external links
**Vulnerability:** External links using `target="_blank"` without `rel="noopener noreferrer"` can allow the opened page to access the original page's `window.opener` object, leading to potential phishing attacks or performance issues.
**Learning:** In minified HTML files with hydration blocks, security attributes must be applied to both the static HTML and the escaped HTML within script tags to prevent client-side hydration from reverting the fixes.
**Prevention:** Always include `rel="noopener noreferrer"` when using `target="_blank"` for external links, and verify coverage in both static and dynamic parts of the DOM.
