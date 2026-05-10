## 2026-05-05 - [Accessibility improvements for sidebar navigation]
**Vulnerability:** Lack of descriptive labels for interactive UI elements.
**Learning:** Screen reader users need explicit labels for icon-only buttons like the sidebar toggle and backdrop.
**Prevention:** Always provide `aria-label` or `aria-labelledby` for buttons that do not contain visible text.

## 2026-05-05 - [Defense in depth for external links]
**Vulnerability:** External links with `target="_blank"` missing `rel="noopener noreferrer"`.
**Learning:** Forgetting security attributes on links created in script blocks or via hydration can leave the site vulnerable even if static links are patched.
**Prevention:** Audit both static HTML and JavaScript-driven content (like hydration blocks) for security attributes.
