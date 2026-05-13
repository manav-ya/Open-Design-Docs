## 2026-05-11 - Surgical Patching of JSON-Encoded HTML
**Vulnerability:** Tabnabbing via `target="_blank"` missing `rel="noopener noreferrer"` in both static HTML and JSON-encoded hydration blocks.
**Learning:** Standard regex or string replacement may fail or cause duplication when dealing with minified files containing both standard HTML and JSON-escaped HTML fragments (e.g., `\"` or `\\\"`).
**Prevention:** Use Python scripts with negative lookaheads and explicit byte/character sequence construction to safely patch minified and escaped content. Verify with mutually exclusive occurrence counts to ensure no regressions in structural integrity.
