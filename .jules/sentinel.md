## 2026-06-18 - Fix Reverse Tabnabbing
**Vulnerability:** Reverse tabnabbing via `target="_blank"` links without `rel="noopener noreferrer"`.
**Learning:** Even within hydration blocks (JSON strings), HTML attributes must be patched to ensure the final hydrated DOM is secure.
**Prevention:** Use automated scripts to scan for `target="_blank"` and ensure `rel="noopener noreferrer"` is present in both static HTML and JavaScript-injected content.
