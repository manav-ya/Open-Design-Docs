## 2026-06-25 - Accessibility labels for sidebar buttons
**Learning:** MDN exports often contain icon-only buttons (like the sidebar toggle and backdrop) that lack descriptive aria-labels, making them inaccessible to screen reader users.
**Action:** Always check for `sidebar-button` and `backdrop` classes in `index.html` and ensure they have appropriate `aria-label` attributes.
