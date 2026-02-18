## 2026-02-18 - Escaped Reverse Tabnabbing in MDN Hydration
**Vulnerability:** External links with `target="_blank"` missing `rel="noopener noreferrer"` in both rendered HTML and escaped JSON hydration blocks.
**Learning:** MDN exports often duplicate content within a `<script type="application/json" id="hydration">` element. Even if the static HTML is patched, client-side hydration can re-introduce vulnerabilities if the JSON source is not also updated.
**Prevention:** When patching MDN-exported sites, use surgical regex that accounts for multiple levels of string escaping (e.g., `\"` or `\\\"`) to ensure both static and dynamic content are secured.
