## 2026-06-10 - Reverse Tabnabbing in MDN Export
Vulnerability: MDN export included links with `target="_blank"` but missing `rel="noopener noreferrer"`, both in static HTML and escaped JSON hydration blocks.
Learning: MDN exports can contain security vulnerabilities in both the visible HTML and the hidden hydration data.
Prevention: Always scan both static tags and escaped JSON strings for `target="_blank"` and ensure `rel="noopener noreferrer"` is present in both.
