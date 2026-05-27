## 2026-05-13 - Tabnabbing Vulnerability in Hydration Data
**Vulnerability:** External links with `target="_blank"` lacked `rel="noopener noreferrer"` in both static HTML and JSON-encoded hydration data.
**Learning:** Security fixes in the static HTML of a hydrated application can be reverted or bypassed by the client-side framework if the underlying hydration data (JSON in a script tag) is not also patched.
**Prevention:** Always search for and patch sensitive attributes in script-based hydration blocks in addition to the main DOM structure.
