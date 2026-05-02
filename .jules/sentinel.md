## 2026-05-01 - [Security Improvement] Add security attributes to external links
**Vulnerability:** External links with `target="_blank"` without `rel="noopener noreferrer"` can expose the site to tabnabbing attacks.
**Learning:** In minified HTML files with hydration, security attributes must be applied to both the static HTML and the hydration script block to prevent regressions.
**Prevention:** Always use a post-build script or linting tool to ensure all external links include `rel="noopener noreferrer"`.
