## 2026-04-29 - [Secure External Links]
**Vulnerability:** External links using `target="_blank"` without `rel="noopener noreferrer"` were vulnerable to tabnabbing, allowing the destination page to gain partial access to the source page via `window.opener`.
**Learning:** Both static HTML and dynamically injected content (e.g., via a `#hydration` script block) must be secured to ensure consistent protection after client-side hydration.
**Prevention:** Always include `rel="noopener noreferrer"` for external links that open in new tabs, and ensure build/export processes preserve these attributes in both static and serialized data.
