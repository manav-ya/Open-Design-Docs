## 2026-06-30 - Reverse Tabnabbing in MDN Hydration Blocks
**Vulnerability:** Reverse Tabnabbing (OWASP A01:2021) via `target="_blank"` links missing `rel="noopener noreferrer"`.
**Learning:** In MDN static exports, many links are stored within an escaped JSON hydration block (`id="hydration"`). Standard HTML attribute patching misses these instances, which can lead to incomplete protection if the site uses client-side hydration.
**Prevention:** Always audit and patch both literal HTML and escaped JSON content for security-sensitive attributes like `rel` and `target`.
