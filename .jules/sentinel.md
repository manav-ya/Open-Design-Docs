## 2026-06-30 - Reverse Tabnabbing in MDN Export
**Vulnerability:** Links using `target="_blank"` without `rel="noopener noreferrer"` allow a malicious destination page to control the original page via `window.opener`.
**Learning:** Static HTML exports (like those from MDN) can have security inconsistencies where some links are patched while others, especially those within serialized JSON blocks, are missed.
**Prevention:** Always verify all instances of `target="_blank"` in the codebase, including those inside script tags or JSON payloads, and ensure they are paired with `rel="noopener noreferrer"`.
