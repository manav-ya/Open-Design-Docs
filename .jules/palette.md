## 2026-06-18 - Improving Navigation Accessibility

**Learning:** Icon-only buttons and overlays (like the sidebar toggle and backdrop) require explicit `aria-label` attributes for screen readers. Redundant `title` attributes that mirror `aria-label` or visually hidden text can cause double-announcements.

**Action:** Add `aria-label` to sidebar controls and remove redundant `title` from the main menu toggle.
