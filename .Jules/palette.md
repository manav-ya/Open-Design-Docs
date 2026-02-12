## 2025-02-12 - [A11y on icon-only buttons]
**Learning:** Icon-only buttons in MDN exports (like .sidebar-button and .backdrop) often lack accessibility labels and titles, making them unusable for screen reader users and providing no tooltips for sighted users.
**Action:** Always check for .sidebar-button and .backdrop in MDN-exported sites and add aria-label, title, and visually-hidden spans.
