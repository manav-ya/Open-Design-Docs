## 2026-06-09 - Missing rel="noopener noreferrer" in MDN Export
**Vulnerability:** External links (`target="_blank"`) missing `rel="noopener noreferrer"` attribute, leading to potential reverse tabnabbing.
**Learning:** In MDN exports, some page content is stored in a `#hydration` script block as escaped HTML strings. Standard security scans might miss these if only looking for literal HTML tags.
**Prevention:** Always scan both the static HTML structure and the JSON-encoded hydration data for security-relevant patterns like `target="_blank"`.
