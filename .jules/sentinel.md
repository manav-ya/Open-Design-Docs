## 2026-05-11 - Fixed Missing Security Attributes in MDN Export
**Vulnerability:** External links using `target="_blank"` lacked `rel="noopener noreferrer"`, and JSON-encoded HTML fragments in the hydration block also missed these attributes.
**Learning:** Security auditing must cover both static HTML and data-encoded fragments (like the #hydration block). When applying automated patches to minified files, use non-global replacements or regex safeguards to prevent attribute duplication.
**Prevention:** Use `re.sub` with negative lookaheads (e.g., `target="_blank"(?!\s*rel="noopener noreferrer")`) to safely apply security attributes without duplication.
