## 2026-06-10 - ARIA Labels for MDN Export Sidebars
**Learning:** Icon-only buttons like 'sidebar-button' and 'backdrop' in MDN-style exports often lack accessible names in the static HTML shell, leading to poor screen reader experiences.
**Action:** Always verify and add 'aria-label' to these specific elements ('Open sidebar' and 'Close sidebar' respectively), ensuring no redundant 'title' attributes are used to prevent double-announcement.
