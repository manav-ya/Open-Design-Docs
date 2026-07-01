## 2026-06-30 - Fix reverse tabnabbing vulnerability
**Vulnerability:** External links with `target="_blank"` were missing `rel="noopener noreferrer"`, exposing the application to reverse tabnabbing attacks where a malicious destination page could potentially gain control over the original page via `window.opener`.
**Learning:** In MDN exports, some external links (e.g., YouTube, Twitter) were identified as missing these attributes in both the static HTML and the JSON-encoded hydration block.
**Prevention:** Always ensure that any link opening in a new tab or window includes `rel="noopener noreferrer"`. For static exports, both the pre-rendered HTML and any client-side hydration payloads must be audited.
