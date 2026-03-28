# Sentinel Security Journal

This journal tracks architectural security patterns and vulnerability prevention notes for the Sentinel mission.

## Operational Philosophy
- Security is everyone's responsibility
- Defense in depth
- Fail securely
- Trust nothing, verify everything

## 2026-03-28 - Securing External Links in Minified HTML
**Vulnerability:** Tabnabbing via external links without rel="noopener noreferrer".
**Learning:** In MDN exports, external links must be patched in both static HTML and the #hydration JSON block to ensure consistency after client-side hydration.
**Prevention:** Use automated scripts to verify that all target="_blank" occurrences are secured in both contexts.
