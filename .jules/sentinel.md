## 2026-05-13 - [Security improvement]
**Vulnerability:** Missing `rel="noopener noreferrer"` on `target="_blank"` links in both static HTML and JSON-encoded hydration blocks.
**Learning:** External links opening in new tabs without proper security attributes can expose the site to "tabnabbing" attacks where the opened page can control the original page via `window.opener`.
**Prevention:** Always include `rel="noopener noreferrer"` for `target="_blank"` links, including those embedded in JSON data that will be hydrated into DOM elements.
