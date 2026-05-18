# Palette Journal

## 2026-05-13 - [Icon-only Button Accessibility]
**Learning:** Icon-only buttons (like sidebar toggles) are common in documentation sites but are often inaccessible to screen readers and lack visual tooltips. Providing both `aria-label` and `title` attributes solves both problems simultaneously without changing the UI layout.
**Action:** Always check for `.sidebar-button`, `.backdrop`, or other icon-only functional elements in HTML exports and ensure they have descriptive labels and titles.
