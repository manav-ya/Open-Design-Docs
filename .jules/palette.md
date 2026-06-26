## 2026-06-25 - Sidebar accessibility in MDN exports
**Learning:** Icon-only buttons like the sidebar toggle and its associated backdrop in MDN exports often lack descriptive ARIA labels, making them unusable for screen reader users despite being critical for mobile navigation.
**Action:** Always verify ARIA labels for buttons that contain only icons or have no visible text content, specifically targeting `sidebar-button` and `backdrop` classes in this design system.
