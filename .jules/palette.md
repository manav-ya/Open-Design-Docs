## 2026-06-18 - Improving Sidebar and Header Accessibility
**Learning:** Icon-only buttons like the sidebar toggle and backdrop require explicit ARIA labels to be accessible to screen reader users. Redundant title attributes that match aria-labels should be removed to avoid double-announcements.
**Action:** Add `aria-label="Open sidebar"` to the `sidebar-button`, `aria-label="Close sidebar"` to the `backdrop`, and remove the redundant `title` from `main-menu-toggle`.
