## 2026-06-22 - Accessibility improvements for icon-only buttons

**Learning:** Icon-only buttons like the sidebar toggle and backdrop in the MDN export lack accessible names, making them unusable for screen reader users. While some buttons like the language switcher have visible text, the sidebar and backdrop rely purely on CSS icons.

**Action:** Added `aria-label="Toggle sidebar"` to the `sidebar-button` and `aria-label="Close sidebar"` to the `backdrop` button to provide clear accessible names.
