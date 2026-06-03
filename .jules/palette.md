## 2026-06-03 - Improved Accessibility for Icon-only Buttons
Learning: Icon-only buttons (sidebar toggle, backdrop, article actions) lacked descriptive labels for screen readers. Redundant use of `title` with identical text is discouraged to avoid double-announcements.
Action: Implement `aria-label` on icon-only buttons in the static HTML shell. For MDN exports, these specific buttons are often outside the hydrated content but should be verified.
