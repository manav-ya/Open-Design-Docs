## 2026-06-03 - Tabnabbing in Hydration Block
**Vulnerability:** Reverse Tabnabbing (missing `rel="noopener noreferrer"`) on `target="_blank"` links.
**Learning:** In MDN exports, content exists both in static HTML and within a minified JSON `#hydration` script block. Security scans and patches must address both locations, as the hydration block is used to re-render or enhance the page client-side.
**Prevention:** Always use regex or parsers that account for escaped quotes (`\"`) when auditing the `#hydration` block.
