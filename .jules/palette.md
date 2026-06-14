## 2026-06-10 - ARIA labels for icon-only buttons
**Learning:** In MDN-style exports, certain interactive elements like the sidebar toggle and backdrop are implemented as icon-only buttons without descriptive text. These require explicit `aria-label` attributes to be accessible to screen reader users.
**Action:** Always audit for icon-only buttons in minified HTML exports and ensure they have descriptive `aria-label` or `title` attributes that don't cause double-announcements.
