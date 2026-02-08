# Sentinel Security Journal

## 2025-02-08 - Tabnabbing Prevention in MDN Export

**Vulnerability:**
External links using `target="_blank"` without `rel="noopener noreferrer"` in a static HTML file with client-side hydration. This allows the opened page to potentially control the original page via `window.opener`.

**Learning:**
In repositories using client-side hydration for static content, security fixes must be applied to both the static HTML and the escaped JSON hydration data to ensure the fix remains effective after hydration.

**Prevention:**
Always use a robust automated script (like Python's `re.sub`) to apply security fixes to files with complex structures like hydration blocks. Ensure that linting or CI checks verify the presence of `rel="noopener noreferrer"` on all external links.
