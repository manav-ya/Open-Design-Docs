## 2026-06-18 - Improve Sidebar and Main Menu Accessibility

**Learning:** Icon-only buttons like the sidebar toggle and backdrop require explicit `aria-label` attributes to be accessible to screen reader users. Redundant `title` attributes that match `aria-label` can cause double-announcements.

**Action:** Added `aria-label` to `sidebar-button` and `backdrop`, and removed redundant `title` from `main-menu-toggle`.
