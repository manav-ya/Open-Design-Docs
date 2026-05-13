## 2026-05-13 - [Security improvement]
**Vulnerability:** External links (`target="_blank"`) missing `rel="noopener noreferrer"`.
**Learning:** Some links in the MDN export, including those in the `#hydration` script block, were missing security attributes.
**Prevention:** Use regex with negative lookahead to ensure all `target="_blank"` links (including JSON-encoded ones) have `rel="noopener noreferrer"`.
