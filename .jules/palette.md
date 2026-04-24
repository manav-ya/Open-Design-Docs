## 2026-04-21 - Accessible Sidebar Controls
**Learning:** Icon-only buttons in the MDN-based UI export, specifically the sidebar toggle and the backdrop, lack descriptive ARIA labels. This makes the primary navigation controls inaccessible to screen reader users.
**Action:** Always audit and add `aria-label` attributes to icon-only buttons that lack text content to ensure they have a descriptive accessible name.
