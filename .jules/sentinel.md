## 2026-05-29 - Missing Secure Link Attributes
Vulnerability: Anchor tags with `target="_blank"` were missing `rel="noopener noreferrer"`, exposing the site to potential tabnabbing attacks.
Learning: MDN exports may contain static HTML and JSON-encoded hydration blocks that both need security hardening.
Prevention: Always scan both static HTML and script blocks for external links and ensure secure attributes are present.
