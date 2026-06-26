# Sentinel Security Journal

## 2026-06-25 - Reverse Tabnabbing Mitigation and CSP Injection
**Vulnerability:** External links using `target="_blank"` without `rel="noopener noreferrer"` were susceptible to reverse tabnabbing, allowing a malicious destination page to gain partial access to the source tab via `window.opener`. Additionally, the lack of a Content Security Policy (CSP) increased the risk of XSS and unauthorized resource loading.

**Learning:** MDN exports often contain a `#hydration` script block with JSON-encoded HTML strings where attributes are single-escaped (e.g., `target=\"_blank\"`). These must be patched separately from static HTML to ensure the vulnerability is mitigated both before and after client-side hydration.

**Prevention:** Always use `rel="noopener noreferrer"` for links that open in new tabs. Implement a restrictive CSP via `<meta>` tags when server-side headers cannot be configured to define a clear trust boundary for scripts, styles, and images.
