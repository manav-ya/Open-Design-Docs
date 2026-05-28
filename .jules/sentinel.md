# Sentinel Security Journal

## 2026-05-28 - Tabnabbing Protection
**Vulnerability:** External links using `target="_blank"` without `rel="noopener noreferrer"` can allow the opened page to access the original page's `window.opener` object, potentially leading to phishing or redirection attacks.
**Learning:** Security scanners often miss vulnerabilities inside script tags containing JSON data; always manually scan and patch JSON-encoded fragments for missing attributes.
**Prevention:** Always include `rel="noopener noreferrer"` for any link with `target="_blank"`. Replicate these changes in client-side hydration data if present.
