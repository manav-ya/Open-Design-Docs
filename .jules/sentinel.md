## 2026-06-25 - Mitigate Reverse Tabnabbing in MDN Export
**Vulnerability:** Reverse tabnabbing via `target="_blank"` links lacking `rel="noopener noreferrer"`.
**Learning:** MDN static exports may contain both literal HTML and JSON-encoded HTML strings (in hydration blocks) that require identical security patches to ensure protection persists after client-side hydration.
**Prevention:** Always audit and patch both static and serialized HTML content for security attributes; automate the process with robust string/regex replacement to handle escaping.
