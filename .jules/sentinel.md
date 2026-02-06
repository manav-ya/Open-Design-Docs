## 2025-02-06 - [Tabnabbing in Static/Hydration Hybrid]
**Vulnerability:** Links with `target="_blank"` missing `rel="noopener noreferrer"` were found in both the static HTML and the escaped JSON hydration block.
**Learning:** In repositories using client-side hydration for static content (like MDN exports), security fixes must be applied to both the static HTML and the JSON data to ensure consistency and prevent the vulnerability from resurfacing after hydration.
**Prevention:** Always verify both HTML and hydration data when applying security attributes to links. Use automated scripts to check for consistency across both formats.
