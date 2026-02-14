## 2025-02-14 - Target Blank Vulnerability in MDN Export

**Vulnerability:** External links using `target="_blank"` without `rel="noopener noreferrer"` can allow the destination page to access the `window.opener` object, potentially leading to tab-nabbing or other security issues.

**Learning:** In MDN exports, security fixes must be applied to both the static HTML and the escaped JSON hydration data to ensure consistency.

**Prevention:** Use automated scripts to scan and fix both HTML and JSON hydration blocks.
