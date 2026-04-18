## 2026-04-18 - Reverse Tabnabbing Protection
**Vulnerability:** External links using `target="_blank"` without `rel="noopener noreferrer"` allow the opened page to access the original page's `window.opener` object, potentially redirecting the user to a malicious site (Reverse Tabnabbing).
**Learning:** Even static HTML exports can contain these vulnerabilities in both the main markup and embedded JSON hydration blocks.
**Prevention:** Always include `rel="noopener noreferrer"` when using `target="_blank"`. Scan both static HTML and application state data (like JSON blocks) for insecure links.
