# Sentinel Security Journal

## 2026-02-13 - Reverse Tabnabbing Vulnerability in MDN Export

**Vulnerability:**
Multiple links with `target="_blank"` were missing `rel="noopener noreferrer"`. This included both static HTML links and escaped links within a client-side hydration JSON block. This vulnerability allows a linked page to gain partial access to the original page via `window.opener`, potentially leading to phishing attacks.

**Learning:**
In repositories using client-side hydration (like MDN exports), security fixes must be applied to both the static HTML and the escaped JSON hydration data. Failure to update the hydration data can result in the vulnerability being reintroduced when the client-side script executes.

**Prevention:**
Always audit both static and dynamic/hydrated content for security attributes. Use automated scripts or regex-based tools to ensure consistency across all formats within a file.
