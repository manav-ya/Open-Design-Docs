# Sentinel Security Journal
This journal tracks architectural security patterns and vulnerability prevention notes.

## 2026-03-21 - Security improvement to prevent tabnabbing on external links
**Vulnerability:** Tabnabbing on external links with `target="_blank"`.
**Learning:** External links in MDN exports appear in both static HTML and `#hydration` JSON blocks. Both must be patched.
**Prevention:** Use `rel="noopener noreferrer"` for all `target="_blank"` links and verify counts in both contexts.
