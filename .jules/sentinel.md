## 2025-05-22 - Tab-nabbing in MDN exports
**Vulnerability:** External links (`target="_blank"`) missing `rel="noopener noreferrer"`.
**Learning:** In repositories using client-side hydration for static content (e.g., MDN exports), security fixes must be applied to both the static HTML and the escaped JSON hydration data to ensure consistency and prevent the vulnerability from being reintroduced upon hydration.
**Prevention:** Use automated scripts (like Python with regex) to identify and fix missing security attributes in both the HTML structure and the hydration script block.
