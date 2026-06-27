## 2026-06-25 - ARIA Labels for Icon-Only Buttons in MDN Exports
**Learning:** Static MDN exports often contain functional icon-only buttons (like sidebar toggles) that lack descriptive ARIA labels, making them inaccessible to screen reader users.
**Action:** Always inspect functional buttons that only contain SVG or icon spans and ensure they have descriptive `aria-label` attributes.
