## 2026-05-29 - Tabnabbing fix in MDN export

Vulnerability: `target="_blank"` links without `rel="noopener noreferrer"` in both static HTML and hydration JSON.
Learning: MDN exports often contain a `#hydration` block with escaped HTML strings that also need to be patched to ensure security fixes persist after the client-side app takes over.
Prevention: Always scan both static HTML and JSON/hydration script blocks for external links and ensure proper `rel` attributes are present.
