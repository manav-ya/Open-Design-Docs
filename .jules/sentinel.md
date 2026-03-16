# Sentinel Journal

## 2026-03-15 - Securing External Links in MDN Exports
**Vulnerability:** Reverse Tabnabbing (CWE-1022)
**Learning:** Static MDN exports may contain 'target="_blank"' links without 'rel="noopener noreferrer"' in both static HTML and escaped JSON hydration blocks.
**Prevention:** Always patch both the static HTML and the '#hydration' script block to ensure security attributes persist after client-side hydration.
