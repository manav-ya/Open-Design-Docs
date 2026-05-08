## 2026-05-05 - Missing security attributes in minified exports
**Vulnerability:** External links (`target="_blank"`) missing `rel="noopener noreferrer"` can allow the linked page to access the original page's `window.opener` object, potentially leading to tab-nabbing or other cross-site security issues.
**Learning:** In minified HTML exports with client-side hydration, security fixes must be applied to both the static HTML and the JSON-encoded HTML fragments within script tags to prevent regressions after hydration.
**Prevention:** Use automated scripts to scan and patch all occurrences of `target="_blank"` in both static and hydrated content during the build or maintenance process.
