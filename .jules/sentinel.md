## 2026-05-13 - Secure External Links in Hydration Blocks
**Vulnerability:** External links with target="_blank" were missing rel="noopener noreferrer" in both static HTML and JSON-encoded hydration data.
**Learning:** Security attributes must be applied to all instances of external links, including those stored in script tags for client-side hydration, as they will eventually be rendered in the DOM.
**Prevention:** Use automated scans or regex-based CI checks that cover both static HTML and script-embedded content to ensure no-opener/no-referrer consistency.
