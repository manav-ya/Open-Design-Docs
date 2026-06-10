## 2026-06-10 - [Accessibility] Missing ARIA labels on icon-only sidebar toggle buttons
**Learning:** In MDN-exported static layouts, functional icon-only buttons like the sidebar toggle and backdrop overlay often lack `aria-label` attributes, making them inaccessible to screen readers.
**Action:** Always verify that icon-only buttons (especially those without visible text or with purely decorative spans) have descriptive `aria-label` attributes.
