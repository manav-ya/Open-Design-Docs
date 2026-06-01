## 2026-05-31 - Fix missing rel="noopener noreferrer" in external links

Vulnerability: External links using target="_blank" were missing rel="noopener noreferrer", exposing the site to potential tabnabbing attacks where the destination page can control the source page via window.opener.

Learning: Security attributes must be applied not only to static HTML tags but also to any HTML strings stored in JSON hydration blocks to ensure the fix persists after client-side rendering.

Prevention: Use automated scripts to scan for target="_blank" patterns across all file formats (HTML, JS, JSON) and enforce the inclusion of security relationship attributes.
