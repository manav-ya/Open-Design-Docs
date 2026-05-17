## 2026-05-13 - JSON-Encoded HTML in Hydration Block
**Vulnerability:** Security attributes (like `rel="noopener noreferrer"`) missing in HTML strings embedded within a `<script id="hydration" type="application/json">` block.
**Learning:** Standard HTML search-and-replace tools may miss vulnerabilities hidden in JSON-encoded strings. These strings are often used for client-side hydration and must be patched separately using escaped sequences (e.g., `target=\\"_blank\\"`) to be effective.
**Prevention:** Always scan both the static DOM and any script/data blocks (like `#hydration`) for security patterns when working with MDN-style exports.
