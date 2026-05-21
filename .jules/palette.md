## 2026-05-13 - Improve sidebar toggle accessibility
**Learning:** Icon-only buttons (like the sidebar toggle) and functional elements (like the backdrop) are inaccessible to screen reader users if they lack descriptive labels.
**Action:** Provide `aria-label` for screen readers and `title` attributes for visual tooltips on all interactive elements that do not have visible text labels.
