## 2026-05-13 - [Universal target="_blank" Security Coverage]
**Vulnerability:** External links using `target="_blank"` without `rel="noopener noreferrer"` (tabnabbing).
**Learning:** In applications using client-side hydration from a static HTML source, security attributes must be applied to BOTH the static HTML `<a>` tags AND the JSON-encoded content within the hydration script (e.g., `#hydration`). Failing to update the hydration data can result in the vulnerability being re-introduced once the client-side JavaScript takes over.
**Prevention:** When patching minified HTML exports, use surgical string replacement or regex with negative lookaheads to ensure all instances (static and dynamic/JSON-encoded) are covered without duplication.
