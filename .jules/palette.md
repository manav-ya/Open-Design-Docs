## 2026-06-22 - MDN Export Sidebar Accessibility

**Learning:** Icon-only buttons like the sidebar toggle and its associated backdrop in MDN exports lack descriptive text, making them inaccessible to screen reader users.

**Action:** Added `aria-label="Open sidebar"` to the `sidebar-button` and `aria-label="Close sidebar"` to the `backdrop` element. Removed redundant `title` from `main-menu-toggle` to prevent double announcements.
