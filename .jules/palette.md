## 2026-05-13 - [Accessibility of icon-only buttons]
**Learning:** Icon-only buttons (like sidebar toggles or backdrops) are often inaccessible to screen reader users because they lack a text label. Adding an `aria-label` provides the necessary context, and a `title` attribute adds a visual tooltip for sighted users.
**Action:** Always check for icon-only buttons and ensure they have descriptive `aria-label` and `title` attributes.
