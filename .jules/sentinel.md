## 2026-05-03 - Secure link implementation
**Vulnerability:** External links using `target="_blank"` without `rel="noopener noreferrer"` (tabnabbing).
**Learning:** In minified HTML exports with hydration blocks, security patches must be applied both to the static HTML and the JSON-encoded HTML within the `#hydration` script to prevent regressions during client-side rendering.
**Prevention:** Always verify both static and hydration content when patching minified documents.
