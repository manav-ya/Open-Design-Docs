## 2026-05-01 - Secured external links in MDN export
**Vulnerability:** External links using `target="_blank"` without `rel="noopener noreferrer"` can allow the opened page to access the original page's `window.opener` object, potentially leading to security risks like tab-nabbing.
**Learning:** In minified and hydrated environments, security attributes must be applied both to the static HTML and within the hydration JSON block to prevent client-side overrides.
**Prevention:** Always include `rel="noopener noreferrer"` for external links and verify both static and dynamic content.
