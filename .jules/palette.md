# Palette UX Journal

This journal tracks critical UX/accessibility learnings discovered while working on the Open Design Docs repository.

## 2026-03-24 - Initializing Palette Journal
**Learning:** The `.jules/` directory and `palette.md` journal are required for tracking UX improvements in this environment.
**Action:** Created the journal and will record significant findings here.

## 2026-03-28 - MDN Export Accessibility Pattern
**Learning:** Minified MDN static exports often contain icon-only buttons (like `.sidebar-button` and `.backdrop`) that lack explicit ARIA labels and textual descriptions in the DOM, making them difficult for screen reader users to identify.
**Action:** Applied a reusable pattern of adding `aria-label`, `title`, and a nested `<span class="visually-hidden">` to these controls to ensure they are fully accessible while maintaining their visual-only icon appearance.
