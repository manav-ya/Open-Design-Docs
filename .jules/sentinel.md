## 2025-02-08 - Secure external links in MDN exports with hydration

**Vulnerability:** External links using `target="_blank"` without `rel="noopener noreferrer"` were found in both static HTML and JSON hydration data.
**Learning:** In projects using client-side hydration (like MDN exports), security fixes to HTML content must be applied twice: once in the static HTML and once in the escaped JSON data within the hydration script. Failing to update the JSON data may result in the vulnerability being reintroduced when the client-side app hydrates.
**Prevention:** Always search for both standard HTML attributes and their escaped versions in JSON blocks when applying security fixes to static files.
