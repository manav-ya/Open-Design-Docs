## 2026-05-13 - [Hardcoded HTML in JSON Hydration]
**Vulnerability:** External links with `target="_blank"` missing `rel="noopener noreferrer"` in both static HTML and JSON-encoded hydration blocks.
**Learning:** Security fixes in modern web apps often need to be applied twice: once in the static SSR/pre-rendered HTML and once in the data used for client-side hydration (e.g. JSON in `<script>` tags). Fixing only one can lead to "vulnerability flicker" or re-introduction of the risk after hydration.
**Prevention:** Always scan for security-sensitive attributes like `target="_blank"` or `onclick` handlers within JSON/Script blocks that contain HTML fragments.
