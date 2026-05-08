## 2026-05-05 - [X] Dual-Layer Security Patching in Minified Exports
**Vulnerability:** Reverse tabnabbing (missing `rel="noopener noreferrer"` on `target="_blank"` links) was found in both static HTML and a JSON-serialized `#hydration` block.
**Learning:** In projects using client-side hydration from minified HTML exports, patching only the static HTML is insufficient as the hydration process may revert security fixes when it re-renders the page using its own serialized data.
**Prevention:** Always search for and patch security vulnerabilities in both the static DOM and any data blocks (like `<script id="hydration" type="application/json">`) that feed client-side rendering engines.
