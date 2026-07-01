## 2026-06-30 - Accessible Sidebar Toggles in MDN Exports
**Learning:** In MDN static exports, structural UI toggles like the 'sidebar-button' (hamburger) and the 'backdrop' (close area) are frequently implemented as icon-only buttons without visual text or ARIA labels, making them inaccessible to screen reader users.
**Action:** Always check for `sidebar-button` and `backdrop` classes in MDN-style exports and ensure they have descriptive `aria-label` attributes like 'Open sidebar' and 'Close sidebar'.
