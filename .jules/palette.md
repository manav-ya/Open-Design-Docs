## 2026-05-13 - Sidebar Accessibility in MDN Export
**Learning:** Icon-only buttons (sidebar toggle and backdrop) require explicit accessibility attributes for screen readers and visual tooltips for discovery.
**Action:** Always provide both `aria-label` (for screen readers) and `title` (for visual tooltips) on structural UI control elements like `.sidebar-button` and `.backdrop`.
