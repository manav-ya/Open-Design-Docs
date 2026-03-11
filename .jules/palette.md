## 2026-03-11 - Accessibility Enhancements for MDN Export
**Learning:** Icon-only buttons in MDN exports (search, clear, sidebar) lack accessible names, making them difficult for screen reader users to understand.
**Action:** Always apply the dual `aria-label` and `title` pattern to icon-only buttons (`.search-button`, `.sidebar-button`, etc.) and provide `aria-label` for overlay elements like `.backdrop`.
