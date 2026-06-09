## 2026-06-07 - Reverse Tabnabbing Vulnerability
**Vulnerability:** Missing `rel="noopener noreferrer"` on anchor tags with `target="_blank"`.
**Learning:** External links opening in a new tab without `noopener` or `noreferrer` allow the destination page to gain partial access to the source page via the `window.opener` object, which can be exploited for phishing attacks (reverse tabnabbing).
**Prevention:** Ensure all `<a>` tags with `target="_blank"` include `rel="noopener noreferrer"`. In this repository, this must be applied both to static HTML and escaped HTML strings within hydration scripts.
