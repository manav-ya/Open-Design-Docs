# Sentinel Security Journal

This journal tracks architectural security patterns and vulnerability prevention notes for this repository.



## 2026-03-19 - Tabnabbing Prevention in MDN Export
**Vulnerability:** Reverse tabnabbing via `target="_blank"` links.
**Learning:** In MDN exports, external links appear in both the static HTML for SEO/initial render and the `#hydration` JSON block for client-side interactivity. Both locations must be patched with `rel="noopener noreferrer"` to ensure security across the full user session.
**Prevention:** Always verify security attributes in both the raw HTML structure and any associated client-side data stores (JSON, script blocks) that may re-render functional elements.
