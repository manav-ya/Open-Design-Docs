## 2026-05-13 - Double-Patching for Hydration
**Vulnerability:** Missing security attributes (e.g., `rel="noopener noreferrer"`) on external links.
**Learning:** In this MDN-style export, links exist both in the rendered HTML and as escaped strings within a JSON `#hydration` block. Patching only the HTML tags is insufficient as client-side hydration can overwrite the DOM with the insecure data from the JSON block.
**Prevention:** Always use surgical string replacement or regex to update both the DOM tags and the corresponding escaped sequences (e.g., `target=\\"_blank\\"`) within the hydration script.
