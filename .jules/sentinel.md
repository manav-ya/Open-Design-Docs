## 2026-04-18 - Securing external links in both HTML and Hydration JSON
**Vulnerability:** Reverse tabnabbing (missing `rel="noopener noreferrer"` on `target="_blank"` links).
**Learning:** In applications using hydration, external links can be present in both static HTML (for initial render) and minified JSON blocks (for client-side state). Both locations must be audited and secured to prevent window object hijacking.
**Prevention:** Use automated scripts or linting rules that scan both static templates and serialized application state for insecure external link patterns.
