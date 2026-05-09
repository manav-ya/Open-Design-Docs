## 2026-05-05 - Missing security attributes on external links in minified HTML
**Vulnerability:** External links with `target="_blank"` were missing `rel="noopener noreferrer"`, exposing the site to potential tab-napping attacks.
**Learning:** In minified files or files containing large JSON-encoded script blocks (like MDN exports), security attributes can be missed if they aren't applied consistently across both static HTML and JavaScript-managed content.
**Prevention:** Use automated scripts with regex negative lookaheads to identify and patch all instances of `target="_blank"` across the entire file, including escaped strings within script blocks.
