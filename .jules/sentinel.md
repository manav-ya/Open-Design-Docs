# Sentinel Security Journal

## 2026-06-10 - Combined Mission Initialization

**Learning:** The MDN export `index.html` contains several `<a>` tags with `target="_blank"` that do not have `rel="noopener noreferrer"`. This is a security vulnerability known as reverse tabnabbing, where the opened page can potentially gain control over the original page via `window.opener`.

**Action:** I will identify and patch these links in both the static HTML and the `#hydration` JSON block to include the `rel="noopener noreferrer"` attribute.
