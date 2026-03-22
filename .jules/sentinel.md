# Sentinel Security Journal
This journal records critical security learnings and architectural patterns discovered during Sentinel missions.

## 2024-03-21 - [HIGH] Fix tabnabbing vulnerability in MDN export
**Vulnerability:** External links with `target="_blank"` lacked `rel="noopener noreferrer"`, making the application vulnerable to tabnabbing.
**Learning:** In MDN exports, external links can exist both in the static HTML and within a `#hydration` JSON block. Client-side hydration can overwrite changes made only to the static HTML, reintroducing the vulnerability if the JSON is not also patched.
**Prevention:** Always patch both the static HTML and the corresponding JSON hydration blocks for any security-related attribute changes in MDN-exported sites.
