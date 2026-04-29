## 2026-04-29 - Securing Links in Hydration Blocks
**Vulnerability:** Reverse Tabnabbing (missing `rel="noopener noreferrer"` on `target="_blank"` links).
**Learning:** In MDN-based exports, security attributes must be patched in both the static HTML and the `#hydration` script's JSON block. Failing to patch the hydration block causes the client-side JS to revert the security fix upon page load.
**Prevention:** Always search for both `target="_blank"` and escaped `target=\"_blank\"` when auditing or patching HTML files that include client-side hydration logic.
