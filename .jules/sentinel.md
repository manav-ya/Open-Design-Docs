# Sentinel Security Journal
Architectural security patterns and vulnerability prevention notes.

## 2026-03-18 - Consistency in Hydrated Environments
**Vulnerability:** Tabnabbing via target="_blank" links.
**Learning:** In MDN-exported sites, links often appear twice: once in static HTML and once in an escaped JSON block for client-side hydration. Patching only the static HTML leaves the application vulnerable once the client-side framework takes over.
**Prevention:** Always perform a dual-context search and patch for both static HTML tags and escaped HTML strings within JSON/script blocks.
