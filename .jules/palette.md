## 2026-05-13 - Accessibility for icon-only buttons
**Learning:** Buttons containing only icons are inaccessible to screen reader users and lack tooltips for mouse users if they don't have `aria-label` or `title` attributes.
**Action:** Always provide both an `aria-label` (for screen readers) and a `title` attribute (for tooltips) on all icon-only interactive elements to ensure a baseline of accessibility and usability.
