## 2026-06-02 - Fix Tabnabbing in MDN Export

Vulnerability: Two external links with `target="_blank"` were missing `rel="noopener noreferrer"`, exposing users to potential tabnabbing attacks.
Learning: MDN exports may contain external links in both static HTML and JSON-encoded hydration blocks that lack security attributes.
Prevention: Always audit both static HTML and hydration scripts for `target="_blank"` and ensure `rel="noopener noreferrer"` is present.
