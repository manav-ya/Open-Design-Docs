## 2026-05-05 - [Improved External Link Security]
**Vulnerability:** External links (`target="_blank"`) without `rel="noopener noreferrer"` can allow the linked page to access the original page's `window.opener` object, potentially leading to phishing attacks (tabnabbing).
**Learning:** In minified files with hydration blocks, security patches must be applied to both the static HTML and the JSON-encoded HTML fragments within the hydration script to prevent the client-side framework from reverting the security fixes.
**Prevention:** Use programmatic patching with regex negative lookaheads to ensure all instances of `target="_blank"` are secured without attribute duplication.
