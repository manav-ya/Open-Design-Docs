## 2026-06-18 - [Improve Sidebar and Toggle Accessibility]
**Learning:** Icon-only buttons like the sidebar toggle and backdrop require explicit `aria-label` attributes for screen reader accessibility. Redundant `title` attributes that match `aria-label` or visually-hidden text should be removed to avoid double-announcements.
**Action:** Added `aria-label` to `sidebar-button` and `backdrop`, and removed redundant `title` from `main-menu-toggle`.
