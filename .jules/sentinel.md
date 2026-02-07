# Sentinel Journal

## 2025-02-07 - [Reverse Tabnabbing in MDN Exports]
**Vulnerability:** External links with `target="_blank"` missing `rel="noopener noreferrer"` (Reverse Tabnabbing), allowing a linked page to potentially redirect the original page to a malicious site.
**Learning:** In repositories using client-side hydration for static content (like this MDN export), security fixes must be applied to both the static HTML content and the escaped JSON hydration data. Failure to update the JSON data can result in the vulnerability being reintroduced when the client-side script hydrates the page and replaces the secure static DOM with insecure data from the JSON.
**Prevention:** Always search for and update security-sensitive attributes in both HTML and JSON hydration blocks. Use automated scripts (e.g., Python with regex) to handle escaped characters in JSON data consistently.
