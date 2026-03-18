# Sentinel Security Journal
## 2026-03-15 - Dual-Context Tabnabbing in MDN Exports
**Vulnerability:** Reverse Tabnabbing (target="_blank") without rel="noopener noreferrer".
**Learning:** In MDN-exported sites, external links often exist in two contexts: the static HTML (for initial render) and a '#hydration' JSON block (for client-side interactivity). Patching only the static HTML results in the security attributes being lost once the client-side framework hydrates the page.
**Prevention:** Always verify if the codebase uses a hydration mechanism and ensure security patches are applied to both the static template and the raw data block used for hydration.
