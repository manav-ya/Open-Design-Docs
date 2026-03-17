# Sentinel Security Journal

This journal tracks architectural security patterns and vulnerabilities identified during missions.

## 2026-03-15 - Tabnabbing Prevention in Hydration Blocks
**Vulnerability:** External links using `target="_blank"` without `rel="noopener noreferrer"` are vulnerable to tabnabbing, where the opened page can gain partial access to the original page's window object.
**Learning:** In MDN-exported sites, security patches must target both the static HTML and the `#hydration` JSON script block. If only one is patched, client-side hydration may revert the security fix.
**Prevention:** Use automated scripts to ensure all instances of functional links (static and escaped) are consistently patched with `rel="noopener noreferrer"`.
