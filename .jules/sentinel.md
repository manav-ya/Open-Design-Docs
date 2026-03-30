# Sentinel Journal

## 2026-03-30 - Initialize Journal
**Architecture Pattern:** Added protection against tabnabbing on external links.
**Strategy:** Ensure all links with `target="_blank"` also have `rel="noopener noreferrer"`. This must be applied consistently in both static HTML and any client-side hydration data (like the `#hydration` JSON block) to prevent vulnerabilities after the page is hydrated.
**Verification:** Use Playwright to check the live DOM for the presence of these attributes on all relevant links.
