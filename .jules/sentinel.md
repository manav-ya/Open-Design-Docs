## 2026-05-13 - Tab-nabbing protection for links
**Vulnerability:** External links with `target="_blank"` were missing `rel="noopener noreferrer"`, which allows the opened page to access the original page via `window.opener`.
**Learning:** Security scanners can miss links hidden in JSON-encoded script blocks (like hydration data), but these are still processed by the browser during hydration.
**Prevention:** Always ensure `rel="noopener noreferrer"` is applied to all external links, even those within data structures that will eventually render to the DOM.
