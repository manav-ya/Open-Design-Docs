## 2025-05-14 - Hydration-Aware Link Security

**Vulnerability:** Missing `rel="noopener noreferrer"` on external links (`target="_blank"`).
**Learning:** In MDN-exported content, fixes must be applied to both the static HTML and the escaped JSON hydration data. If only the HTML is fixed, the vulnerability can be reintroduced when the page hydrates on the client side.
**Prevention:** Always search for and fix both the rendered HTML tags and their corresponding representations in the `<script id="hydration">` block.
