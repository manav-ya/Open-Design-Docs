## 2026-05-13 - Security attributes for external links
**Vulnerability:** External links using `target="_blank"` without `rel="noopener noreferrer"` can expose the site to tab-nabbing attacks.
**Fix:** Applied `rel="noopener noreferrer"` to all 19 static links and 2 hydration links in `index.html`.
**Verification:** Confirmed counts of `target="_blank"` matches `rel="noopener noreferrer"` using `grep`.
