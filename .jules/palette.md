# Palette UX Journal
Critical UX and accessibility learnings from micro-improvement missions.

## 2026-03-18 - Accessible Interactive Elements in Static Exports
**UX Pattern:** Micro-interactions (like sidebars and backdrops) in static documentation exports often lack necessary ARIA attributes for screen readers because they are styled via CSS but functional via JS.
**Learning:** Adding 'aria-label' and 'title' to non-text buttons (like 'sidebar-button' and 'backdrop') ensures they are identifiable to assistive technology, fulfilling basic ATAG/WCAG requirements in a lightweight manner.
**Verification:** Use Playwright to verify that these attributes are correctly injected and persistent in the DOM after page load.
