# Palette Journal

## 2026-03-15 - Improving Sidebar Accessibility in MDN Exports
**Pattern:** When working with MDN-exported static HTML, ensure that sidebar toggle and backdrop buttons have explicit accessibility attributes.
**Learning:** Functional elements like '.sidebar-button' and '.backdrop' often lack labels in the minified export. Adding 'aria-label' and 'title' ensures screen readers can identify these controls.
**Context:** In MDN exports, these elements are often buried in minified HTML, requiring surgical precision to update without corrupting the surrounding structure.
