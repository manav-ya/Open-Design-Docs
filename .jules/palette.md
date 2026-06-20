## 2026-06-18 - Accessibility improvements for icon-only buttons in MDN export
**Learning:** Icon-only buttons like the sidebar toggle and backdrop in the MDN export lack descriptive ARIA labels, making them inaccessible to screen reader users. Additionally, redundant `title` attributes on buttons that already have `aria-label` can cause double-announcements.
**Action:** Always provide descriptive `aria-label` attributes for icon-only buttons ('Open sidebar', 'Close sidebar') and remove redundant `title` attributes when an `aria-label` is already present.
