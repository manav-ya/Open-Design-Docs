## 2026-04-18 - Reverse Tabnabbing in MDN Export
**Vulnerability:** External links using `target="_blank"` without `rel="noopener noreferrer"`.
**Learning:** Static HTML exports can contain unsecured external links in both static markup and hydration scripts.
**Prevention:** Audit all `target="_blank"` instances and ensure they are secured with `rel="noopener noreferrer"` to prevent the new page from accessing the `window.opener` object.
