# Sentinel Journal

This journal is reserved for CRITICAL security learnings specific to this codebase.

## 2026-06-21 - Defense against reverse tabnabbing in minified MDN exports
**Vulnerability:** External links with `target="_blank"` were missing `rel="noopener noreferrer"`, exposing users to potential "reverse tabnabbing" attacks.
**Learning:** In minified MDN exports, these attributes can exist both in literal HTML and as JSON-encoded strings within a `#hydration` script block. A surgical approach is necessary to patch both occurrences without corrupting the file or reformatting minified lines.
**Prevention:** Always verify both literal and escaped HTML attributes in the primary entry point of this repository.
