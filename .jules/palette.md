## 2026-04-29 - Improved Sidebar Navigation Accessibility
**Learning:** Documentation sites often use icon-only buttons for sidebars and transparent backdrops for closing them. Without descriptive ARIA labels, these critical navigation elements are unreachable or confusing for screen reader users.
**Action:** Always provide explicit `aria-label` attributes (e.g., "Toggle sidebar", "Close sidebar") to buttons that lack text content or serve as interactive overlays.
