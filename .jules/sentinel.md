## 2025-05-14 - Reverse Tabnabbing in MDN Exports
**Vulnerability:** External links with `target="_blank"` missing `rel="noopener noreferrer"`.
**Learning:** In MDN-exported sites, links often appear in two places: the static HTML and the JSON hydration block. Fixes must be applied to both to ensure they persist after client-side hydration. Additionally, large files may have many elements on a single line (e.g., line 504), requiring precise regex patching.
**Prevention:** Use a robust regex that handles both standard HTML and escaped JSON strings to apply security attributes to all relevant anchor tags.
