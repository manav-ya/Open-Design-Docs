## 2025-05-14 - Tabnabbing in MDN-exported sites
**Vulnerability:** Reverse Tabnabbing via `target="_blank"` missing `rel="noopener noreferrer"`.
**Learning:** In MDN-exported sites, the same content often exists in both the static HTML and an escaped JSON hydration block. Security fixes must be applied to both locations to prevent the vulnerability from being re-introduced during client-side hydration.
**Prevention:** Use regex-based patching that accounts for different levels of character escaping (e.g., `\" ` vs `\\\" `) to ensure consistency between HTML and hydration data.
