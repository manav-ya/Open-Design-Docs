# Sentinel Security Journal

This journal tracks architectural security patterns and vulnerability prevention notes for the Open Design Docs project.

## 2026-03-26 - Initializing Journal
**Vulnerability:** N/A
**Learning:** Initializing the journal as part of the Sentinel security mission.
**Prevention:** N/A

## 2026-03-26 - Securing external links against tabnabbing
**Vulnerability:** External links with `target="_blank"` missing `rel="noopener noreferrer"`.
**Learning:** In MDN-like exports, insecure links may exist both in static HTML and within a `#hydration` JSON script block. To ensure security persists after client-side hydration, both locations must be patched consistently.
**Prevention:** Use automated scripts to scan and patch all instances of `target="_blank"`, including escaped occurrences within JSON data blocks.
