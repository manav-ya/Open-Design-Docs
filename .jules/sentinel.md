# Sentinel Security Journal

This journal tracks architectural security patterns and vulnerability prevention notes.

## 2026-03-15 - Initializing Sentinel
**Vulnerability:** Tabnabbing on external links.
**Learning:** External links with target="_blank" should always include rel="noopener noreferrer" to prevent the opened page from gaining access to the original page's window object.
**Prevention:** Automate checks for target="_blank" and ensure rel attributes are present.
