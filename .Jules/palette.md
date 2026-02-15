## 2025-05-14 - Improve sidebar button accessibility
**Learning:** In MDN-exported static sites, icon-only buttons like the sidebar toggle (.sidebar-button) and the mobile backdrop (.backdrop) often lack critical accessibility attributes (aria-label, title) and descriptive hidden text.
**Action:** Always audit icon-only buttons in MDN exports and ensure they have aria-label, title, and a .visually-hidden span with descriptive text.
