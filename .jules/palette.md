# Palette UX Journal

## 2026-02-13 - Improving Sidebar Accessibility

**Learning:**
Icon-only buttons, such as the sidebar toggle and its closing backdrop in MDN-exported sites, often lack accessible names. This makes them unusable for screen reader users and provides no tooltips for sighted users.

**Action:**
Ensure all icon-only buttons have `aria-label` for screen readers and `title` for hover tooltips. Specifically, target `.sidebar-button` and `.backdrop` elements in MDN exports.
