# Sentinel Security Journal

This journal records critical security learnings and architectural patterns discovered during security missions.

## 2026-03-15 - Initial Security Assessment
**Vulnerability:** External links with `target="_blank"` missing `rel="noopener noreferrer"`.
**Learning:** In MDN exports, these links exist in both static HTML and a JSON hydration block. Both must be patched to ensure security remains after client-side hydration.
**Prevention:** Always search for both HTML and escaped JSON representations of security-sensitive patterns.
