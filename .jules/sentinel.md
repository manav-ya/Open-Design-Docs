## 2026-04-24 - Reverse Tabnabbing in Hydration Block
**Vulnerability:** External links with `target="_blank"` missing `rel="noopener noreferrer"` were found in both the static HTML and within a minified JSON `#hydration` script block.
**Learning:** Security audits of static exports must include inspection of application state data (e.g., JSON in `<script>` tags), as these links may be used to hydrate the UI and could re-introduce vulnerabilities if not properly secured at the source.
**Prevention:** Use automated scanners or surgical regex that specifically targets escaped link patterns (e.g., `target=\\\"_blank\\\"`) in addition to standard HTML attributes.
