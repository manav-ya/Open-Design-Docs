# Sentinel Journal

## 2026-06-17 - Inconsistent link counts in minified MDN exports
**Vulnerability:** Reverse tabnabbing via `target="_blank"` missing `rel="noopener noreferrer"`.
**Learning:** In this MDN export, links appear both in literal HTML and as escaped strings within a `#hydration` JSON block. `grep` counts 21 occurrences (19 literal, 2 escaped), but Playwright only finds 19 unique links in the hydrated DOM, confirming that the escaped strings are used to hydrate existing DOM nodes.
**Prevention:** Always patch both the static HTML and the hydration block to ensure security attributes persist after client-side hydration.
