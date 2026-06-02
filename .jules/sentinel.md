## 2026-06-02 - Hydration Persistence for Security Fixes
**Vulnerability:** Tabnabbing (missing `rel="noopener noreferrer"` on `target="_blank"` links).
**Learning:** In MDN-exported static sites, fixing vulnerabilities only in the static HTML is insufficient because the client-side hydration block (`#hydration`) contains escaped HTML strings that will overwrite the DOM. Security fixes must be applied to both the static tags and their escaped counterparts in the JSON script block.
**Prevention:** Always scan the `#hydration` script block for escaped HTML patterns when patching the main `index.html` file.
