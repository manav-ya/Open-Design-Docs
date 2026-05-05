# Sentinel Journal

## 2026-05-03 - [Security Enhancement] Target "_blank" vulnerability
**Vulnerability:** External links using `target="_blank"` without `rel="noopener noreferrer"` can lead to tabnabbing attacks and performance issues.
**Learning:** In minified MDN exports, these links exist both in static HTML and within a JSON-encoded hydration block (`#hydration`). Both must be patched to ensure the security fix persists after client-side hydration.
**Prevention:** Always verify both static and dynamic/hydrated content for security attributes.
