## 2025-02-11 - Mandatory dual-fix for MDN-exported content
**Vulnerability:** Reverse Tabnabbing (missing `rel="noopener noreferrer"` on `target="_blank"` links).
**Learning:** In MDN-exported content, links are often present in two places: the static HTML for initial render and an escaped JSON hydration block (`<script type="application/json" id="hydration">`) for client-side state. Fixing only the HTML allows the vulnerability to resurface once the application hydrates.
**Prevention:** Always use automated scripts (e.g., Python with `re.sub`) to apply security fixes to both standard HTML and escaped JSON attributes within the same file to ensure consistency and persistent protection.
