## 2025-06-25 - Accessibility improvements for icon-only buttons
**Learning:** In minified MDN exports, critical navigation controls like the mobile sidebar toggle and its backdrop often lack descriptive ARIA labels, making them invisible to screen reader users despite having clear visual intent.
**Action:** Always audit `sidebar-button` and `backdrop` classes in exported HTML for missing `aria-label` attributes and apply them surgically to preserve structural integrity.
