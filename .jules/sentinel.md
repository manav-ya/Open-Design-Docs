# Sentinel Journal

This journal records critical security learnings and patterns discovered during security missions.

## 2026-03-16 - Tabnabbing Prevention in Hybrid MDN Exports
**Vulnerability:** Reverse Tabnabbing (target="_blank" without rel="noopener noreferrer").
**Learning:** In MDN-exported sites, links often appear twice: once in static HTML and once in a `#hydration` JSON script block. Both must be patched to maintain security after client-side hydration.
**Prevention:** Use surgical string replacement in both contexts to ensure all instances of `target="_blank"` are secured.
