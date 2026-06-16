## 2026-06-10 - Sidebar and Main Menu Accessibility

**Learning:** Icon-only buttons like the sidebar toggle and backdrop require explicit `aria-label` attributes for screen reader support. Redundant `title` attributes that mirror existing `aria-label` content should be removed to avoid double-announcements.

**Action:** Added `aria-label` to `sidebar-button` and `backdrop`, and removed redundant `title` from `main-menu-toggle`.
