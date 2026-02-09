# Palette's Journal

## 2025-05-14 - Icon-only button accessibility
**Learning:** Icon-only buttons in this MDN-exported interface (specifically the sidebar toggle) are missing accessible names, titles, and visually hidden text. This is a recurring pattern where structural UI elements are less accessible than the main content.
**Action:** Audit all icon-only buttons and ensure they have `aria-label`, `title`, and a `<span class="visually-hidden">` element for maximum compatibility.
