## 2026-06-10 - ARIA labels for icon-only navigation elements
**Learning:** In MDN exports, elements like the `sidebar-button` and `backdrop` are strictly icon-only and lack descriptive text. Adding `aria-label` is essential for screen reader accessibility. However, adding a `title` attribute with the same text as the `aria-label` can cause redundant announcements in some screen readers and should be avoided.
**Action:** Always provide unique `aria-label` attributes to icon-only buttons and avoid redundant `title` attributes unless they provide additional unique information.
