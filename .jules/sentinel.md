## 2026-05-01 - Preventing Tab-nabbing in MDN Export
**Vulnerability:** External links with `target="_blank"` missing `rel="noopener noreferrer"` allow the opened page to access the original page via `window.opener`, potentially leading to phishing attacks.
**Learning:** In minified MDN-style exports, security fixes must be applied both to the static HTML and the embedded JSON hydration block to prevent client-side script from reverting the fix.
**Prevention:** Always verify if HTML content is duplicated in hydration scripts and patch both locations.
