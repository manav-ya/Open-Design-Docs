## 2026-04-21 - [Securing External Links in Minified HTML and JSON]
**Vulnerability:** External links with `target="_blank"` were missing `rel="noopener noreferrer"`, exposing the application to reverse tabnabbing.
**Learning:** In a minified HTML export, security vulnerabilities can be present in both the static HTML and within escaped JSON blocks used for application hydration. Both must be audited and secured.
**Prevention:** Always use automated scanners that inspect both the static DOM and the script-based state data for insecure link patterns.
