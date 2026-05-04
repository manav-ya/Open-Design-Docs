## 2026-05-03 - [security improvement]
**Vulnerability:** External links (`target="_blank"`) missing `rel="noopener noreferrer"` can expose the site to reverse tabnabbing attacks, allowing the opened page to redirect the original page.
**Learning:** Even minified exports need consistent security attributes across both static HTML and JavaScript-driven hydration blocks.
**Prevention:** Always include `rel="noopener noreferrer"` for external links and verify coverage in all code paths.
