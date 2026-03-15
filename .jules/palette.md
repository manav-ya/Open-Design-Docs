# Palette Journal

## 2026-03-15 - [Accessible Sidebar Controls]
**Learning:** Icon-only buttons in MDN-exported static HTML often lack descriptive ARIA labels and titles, making them inaccessible to screen reader users and providing no tooltips for sighted users. Maintaining consistency with existing patterns (like the main-menu-toggle) requires both ARIA attributes and visually-hidden spans.
**Action:** Always verify that functional icons like sidebar toggles and backdrops have `aria-label`, `title`, and a `<span class="visually-hidden">` element to ensure full accessibility and UX consistency.
