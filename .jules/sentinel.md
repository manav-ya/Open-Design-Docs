## 2026-06-10 - Missing noopener noreferrer on external links
Vulnerability: Several links with `target="_blank"` lacked `rel="noopener noreferrer"`.
Learning: MDN exports may contain external links in both static HTML and JSON-encoded hydration blocks that miss security attributes.
Prevention: Audit all `target="_blank"` occurrences in both static and script contexts for proper `rel` attributes.
