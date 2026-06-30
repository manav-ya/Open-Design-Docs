## 2026-06-30 - Enhance accessibility for icon-only sidebar buttons
**Learning:** In MDN exports, some interactive elements like the sidebar toggle and backdrop are icon-only buttons without descriptive text or aria-labels, making them inaccessible to screen reader users.
**Action:** Always check for `button` elements that only contain icons and ensure they have descriptive `aria-label` attributes.
