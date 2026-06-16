## 2026-06-10 - Reverse Tabnabbing Mitigation

**Vulnerability:** Reverse tabnabbing via `target="_blank"` without `rel="noopener noreferrer"`, allowing a linked page to potentially control the parent window via `window.opener`.

**Learning:** In MDN exports, some links are literal HTML while others are JSON-escaped in hydration blocks; both require patching to ensure full coverage.

**Prevention:** Always pair `target="_blank"` with `rel="noopener noreferrer"` and verify both static and dynamic/hydrated content.
