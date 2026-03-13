# Sentinel Journal

## 2025-01-24: Tabnabbing Prevention in Hydrated MDN Exports
- Vulnerability: External links (`target="_blank"`) without `rel="noopener noreferrer"` are vulnerable to tabnabbing, where the destination page can control the source page via `window.opener`.
- Pattern: In MDN-exported sites, external links appear in two places: the static HTML and the `#hydration` JSON block. Both must be patched to ensure security remains after client-side hydration.
- Verification: Use a Python script for surgical string replacement to handle the multi-level escaping required within the JSON block.
