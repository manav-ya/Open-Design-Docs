# Palette UX Journal

This journal records critical UX and accessibility learnings discovered during the micro-enhancement missions.

## 2026-03-17 - [Accessible Sidebar Controls]
**Learning:** Functional buttons that only contain icons (like sidebar toggles or backdrops) are invisible to screen readers if they lack descriptive text or ARIA labels. In minified MDN exports, these often appear as `sidebar-button` and `backdrop` classes.
**Action:** Always ensure icon-only buttons have `aria-label` for screen readers and `title` for visual tooltips, and verify that these exist in both static HTML and hydration blocks if applicable.
