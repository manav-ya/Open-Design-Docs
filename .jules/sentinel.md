## 2026-04-05 - [Secure external links]
**Vulnerability:** External links using `target="_blank"` without `rel="noopener noreferrer"` can allow the linked page to access the original page's `window.opener` object, potentially leading to performance issues or security risks like tab-nabbing.
**Learning:** Security must be applied consistently across both static HTML and dynamically injected content (like JSON hydration blocks).
**Prevention:** Always include `rel="noopener noreferrer"` when using `target="_blank"`.
