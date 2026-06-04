## 2026-06-03 - Missing security attributes on external links
Vulnerability: `<a>` tags with `target="_blank"` were missing `rel="noopener noreferrer"`, exposing the site to reverse tabnabbing attacks.
Learning: MDN exports may contain external links in both static HTML and escaped JSON-encoded HTML strings within script blocks (like `#hydration`), both of which need to be audited for security.
Prevention: Use automated surgical patching scripts that scan both static and escaped HTML patterns to ensure all external links have proper security attributes.
