## 2025-02-05 - [Reverse Tabnabbing in Static Exports]
**Vulnerability:** External links with `target="_blank"` lacked `rel="noopener noreferrer"`, making the site vulnerable to reverse tabnabbing.
**Learning:** In applications using client-side hydration (like MDN's static exports), security fixes must be applied to BOTH the static HTML and the hydration JSON data to ensure consistency after the app boots.
**Prevention:** Use linting rules or automated scripts to ensure all external links with `target="_blank"` have the proper `rel` attribute in both HTML and data templates.
