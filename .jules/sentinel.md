## 2026-06-04 - Reverse Tabnabbing Protection
Vulnerability: Missing `rel="noopener noreferrer"` on `target="_blank"` links in MDN export.
Learning: MDN exports may contain links that open in new tabs without security attributes, allowing potential window.opener manipulation.
Prevention: Always audit static and hydrated HTML for `target="_blank"` and ensure `rel="noopener noreferrer"` is present.
