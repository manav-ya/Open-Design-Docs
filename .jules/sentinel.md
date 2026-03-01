## 2023-11-20 - Fix reverse tabnabbing vulnerability
**Vulnerability:** External links using `target="_blank"` without `rel="noopener noreferrer"`.
**Learning:** In MDN-exported sites, `target="_blank"` can appear in both the static HTML and within the JSON hydration block. Any automated security patches must address both contexts to be effective.
**Prevention:** Use a script or a post-build step to verify and inject `rel="noopener noreferrer"` into all external links.
