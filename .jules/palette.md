## 2026-05-11 - Accessibility labels for icon-only buttons
**Learning:** Icon-only buttons (like sidebar toggles and backdrops) are often inaccessible to screen reader users because they lack descriptive text. Providing both `aria-label` for screen readers and `title` for visual tooltips ensures a better experience for all users.
**Action:** Always check icon-only buttons for descriptive labels and add `aria-label` and `title` if missing.
