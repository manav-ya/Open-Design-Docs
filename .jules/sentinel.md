## 2024-05-24 - Tabnabbing Prevention in MDN Export
**Vulnerability:** External links (`target="_blank"`) lacked `rel="noopener noreferrer"`, exposing users to tabnabbing attacks where the destination site can gain control over the opener page via `window.opener`.
**Learning:** In MDN-exported sites, security fixes for external links must be applied both to the static HTML markup and the escaped duplicates within the `#hydration` JSON block to prevent the fix from being reverted during client-side hydration.
**Prevention:** Use a script to audit and patch both static and JSON-embedded HTML strings, ensuring `rel="noopener noreferrer"` is present on all `target="_blank"` links.
