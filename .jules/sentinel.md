## 2026-05-13 - [Security improvement]
**Vulnerability:** Missing `rel="noopener noreferrer"` on `target="_blank"` links in both static HTML and JSON-encoded hydration blocks.
**Learning:** Security attributes must be applied to all instances of external links, including those embedded within JSON data used for client-side hydration, to prevent tab-nabbing.
**Prevention:** Use comprehensive scanning (e.g., regex that accounts for JSON escaping) to identify and patch all occurrences of `target="_blank"`.
