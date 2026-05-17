## 2026-05-13 - Tabnabbing Protection in Minified MDN Export
**Vulnerability:** External links using `target="_blank"` lacked `rel="noopener noreferrer"`, exposing users to tabnabbing attacks.
**Learning:** In minified HTML exports, links can exist both in static HTML and within JSON-encoded hydration blocks (using escaped quotes like `target=\"_blank\"`).
**Prevention:** Use surgical regex patching with negative lookaheads to apply `rel="noopener noreferrer"` to both static and escaped JSON links without causing attribute duplication.
