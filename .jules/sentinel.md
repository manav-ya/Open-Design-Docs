## 2026-02-10 - Tabnabbing Vulnerability in Static MDN Export
**Vulnerability:** Links with `target="_blank"` missing `rel="noopener noreferrer"`.
**Learning:** In repositories using client-side hydration for static content (e.g., MDN exports), security fixes must be applied to both the static HTML and the escaped JSON hydration data to ensure consistency and prevent the vulnerability from being reintroduced upon hydration.
**Prevention:** Always audit both the rendered HTML and the hydration JSON for secure link attributes.
