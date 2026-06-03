## 2026-06-03 - [Tabnabbing in Hydrated MDN Export]
**Vulnerability:** Several anchor tags with `target="_blank"` were missing `rel="noopener noreferrer"`, exposing the site to reverse tabnabbing.
**Learning:** In MDN-exported static sites, content often exists twice: once in the static HTML for SEO/initial load, and once inside a minified JSON `#hydration` block for client-side interactivity. Security fixes must be applied to both locations to be effective.
**Prevention:** Always scan both the static HTML structure and any embedded JSON content blocks (like `#hydration`) when applying security attributes to elements.
