# Palette UX Journal

## 2026-05-28 - Sidebar Accessibility
**Learning:** Icon-only buttons like `sidebar-button` and `backdrop` (which acts as a close button) are invisible to screen readers without proper `aria-label` and `title` attributes.
**Action:** Always provide descriptive `aria-label` and `title` for icon-only interactive elements. For this repository, use 'Open sidebar' for `sidebar-button` and 'Close sidebar' for `backdrop`.
