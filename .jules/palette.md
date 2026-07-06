# Palette Mission Journal

This journal records critical UX and accessibility learnings.

## 2026-06-30 - Missing ARIA labels in MDN exports
**Learning:** MDN-exported HTML frequently contains icon-only buttons (like sidebar toggles and backdrops) that lack descriptive ARIA labels, making them inaccessible to screen reader users.
**Action:** Always audit minified HTML exports for buttons with the 'has-icon' class or those that serve as structural toggles (e.g., 'sidebar-button', 'backdrop') and ensure they have meaningful `aria-label` attributes.
