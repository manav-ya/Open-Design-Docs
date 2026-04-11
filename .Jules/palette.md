## 2026-04-05 - Sidebar accessibility patterns

**Learning:** Icon-only buttons for critical navigation (like sidebar toggles and backdrops) often lack accessible names in static exports, making them unusable for screen reader users. Descriptive labels like "Toggle sidebar" and "Close sidebar" provide the necessary context.

**Action:** Always check for .sidebar-button and .backdrop elements in MDN-style exports and ensure they have descriptive ARIA labels, as they are pure icon buttons.
