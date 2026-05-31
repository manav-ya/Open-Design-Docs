## 2026-05-30 - Fix Tabnabbing in MDN Export
Vulnerability: Links with target="_blank" lacked rel="noopener noreferrer", exposing users to tabnabbing attacks.
Learning: MDN exports may contain vulnerabilities in both static HTML and JSON-encoded hydration blocks.
Prevention: Always scan for target="_blank" and ensure the presence of rel attributes in all HTML fragments, including those within scripts.
