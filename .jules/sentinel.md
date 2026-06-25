## 2026-06-22 - Client-side Content Security Policy via Meta Tag
**Vulnerability:** Lack of server-side security headers (CSP, etc.) in a static-file deployment environment.
**Learning:** In environments where server-side headers cannot be configured (e.g., simple static hosting), a `<meta http-equiv="Content-Security-Policy" ...>` tag can provide a fallback defense-in-depth layer.
**Prevention:** Always include basic security meta tags in the `<head>` of static entry points when server configuration is out of reach.

## 2026-06-22 - Patching JSON-encoded HTML links
**Vulnerability:** Links within a client-side hydration script (`#hydration`) were missing security attributes present in the static HTML.
**Learning:** Security fixes for links (like `rel="noopener noreferrer"`) must be applied both to the static HTML and any JSON-encoded templates used for client-side hydration to ensure consistency.
**Prevention:** When scanning for insecure links, search for both literal `target="_blank"` and escaped versions like `target=\\"_blank\\"`.
