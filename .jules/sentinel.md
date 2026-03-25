# Sentinel Security Journal

This journal tracks architectural security patterns and vulnerability prevention notes for the Open Design Docs project.

## 2026-03-24 - Initializing Sentinel Journal
**Vulnerability:** Potential tabnabbing on external links in MDN exports.
**Learning:** External links using `target="_blank"` without `rel="noopener noreferrer"` can allow the opened page to redirect the original page. In this repository, both static HTML and the `#hydration` JSON block must be secured.
**Prevention:** Always include `rel="noopener noreferrer"` for external links and verify both static and hydrated states.
