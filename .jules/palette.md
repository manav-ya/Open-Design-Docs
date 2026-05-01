## 2026-05-01 - Sidebar Accessibility Patterns
**Learning:** In this MDN-based UI export, the sidebar toggle and backdrop buttons lack descriptive ARIA labels, making them inaccessible to screen reader users who only hear "button" without context.
**Action:** Always apply `aria-label="Toggle sidebar"` to the `.sidebar-button` and `aria-label="Close sidebar"` to the `.backdrop` element when maintaining this template to ensure clear navigational context.
