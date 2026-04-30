## 2026-04-29 - Secured external links with noopener noreferrer
**Vulnerability:** External links using `target="_blank"` without `rel="noopener noreferrer"` can allow the destination page to access the original page via `window.opener`, potentially leading to phishing or performance issues.
**Learning:** In minified HTML with hydration blocks, both static HTML and JSON-encoded HTML must be patched. The escaping in JSON blocks requires careful matching (e.g., `target=\\"_blank\\"`).
**Prevention:** Always include `rel="noopener noreferrer"` for external links with `target="_blank"`. Use linting rules to enforce this automatically.
