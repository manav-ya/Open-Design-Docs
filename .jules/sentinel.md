## 2025-02-12 - Missing Security Attributes on External Links

**Vulnerability:** External links (`target="_blank"`) were found missing the `rel="noopener noreferrer"` attribute. This makes the application vulnerable to "tabnabbing," where a malicious linked page can gain partial access to the original page's `window.opener` object and redirect the user to a phishing site.

**Learning:** In static sites exported from MDN or similar platforms, security fixes must be applied both to the static HTML content and the escaped JSON hydration data to ensure consistency. If only the HTML is fixed, the vulnerability might be reintroduced when the client-side hydration script executes.

**Prevention:** Always use a security-conscious linting rule or a post-processor to ensure all links with `target="_blank"` also have `rel="noopener noreferrer"`. When working with hydration-based frameworks, verify that the fix is applied to the data source or the serialization logic as well.
