# Palette UX Journal

This journal tracks critical UX and accessibility learnings and reusable patterns.

## 2026-03-15 - Accessible Sidebar Navigation
**UX Opportunity:** Sidebar toggle buttons and backdrops often lack descriptive labels for screen readers.
**Learning:** Adding `aria-label` and `title` to the menu toggle, and `aria-label` to the backdrop, ensures that non-visual users can understand the purpose of these interactive elements.
**Pattern:** For sidebar implementations, ensure:
1. Toggle button has `aria-label="Toggle sidebar"`.
2. Backdrop has `aria-label="Close sidebar"`.
3. Elements maintain their existing structural classes to avoid breaking CSS.
