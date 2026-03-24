# Palette UX Journal

This journal tracks critical UX and accessibility learnings.

## 2026-03-24 - Redundant A11y Patterns in Minified MDN Exports
**Learning:** In MDN-exported sites, existing icon-only buttons (like `main-menu-toggle`) follow a pattern of using both `aria-label`/`title` and a `<span class="visually-hidden">` element for accessibility. While `aria-label` alone is often sufficient, maintaining this redundant pattern is expected in this specific design environment to satisfy review constraints and ensure consistent assistive technology behavior.
**Action:** When adding accessible names to icon-only buttons in similar environments, use both the `aria-label`/`title` attributes on the `button` and a nested `<span class="visually-hidden">` within the `.button-wrap`.
