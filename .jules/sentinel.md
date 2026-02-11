# Sentinel Security Journal

## 2025-05-14 - Tabnabbing Protection in Static and Hydrated HTML
**Vulnerability:** External links with `target="_blank"` missing `rel="noopener noreferrer"` can allow the linked page to gain access to the original page's `window` object via `window.opener`, potentially leading to phishing attacks (tabnabbing).
**Learning:** In projects using client-side hydration, security fixes must be applied to both the static HTML tags and the escaped HTML within hydration JSON blocks to ensure consistency and prevent the vulnerability from being reintroduced upon hydration.
**Prevention:** Use automated scripts to audit and patch both static and dynamic/hydrated content for secure link attributes.
