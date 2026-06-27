## 2026-06-25 - Sidebar Accessibility Improvement

**Learning:** Icon-only buttons like the sidebar toggle and backdrop in MDN exports lack descriptive accessible names, making them unusable for screen reader users.

**Action:** Ensure all functional icon-only buttons have explicit aria-label attributes that describe their action (e.g., "Open sidebar", "Close sidebar").
Audit complete. Sidebar buttons are now accessible to screen readers.
