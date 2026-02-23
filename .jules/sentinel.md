## 2025-02-23 - Secure Link Enhancement in MDN Exports
**Vulnerability:** Reverse Tabnabbing via `target="_blank"`.
**Learning:** In MDN-exported sites, security fixes must be applied to both static HTML and JSON hydration blocks. However, audit comments should only be placed in the static HTML to avoid breaking JSON hydration.
**Prevention:** Use regex with backreferences to match varying levels of escaping in the hydration block, and strictly exclude the hydration block from comment injection.
