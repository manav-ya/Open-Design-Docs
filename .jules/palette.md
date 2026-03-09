## 2025-05-14 - Standardizing Icon-Only Buttons
**Learning:** In MDN-exported sites, several interactive elements like the sidebar toggle and search buttons lack accessible names (aria-label/title), which prevents screen reader users from understanding their purpose. Standardizing these with both attributes ensures both a11y and visible tooltips on hover.
**Action:** Always verify that every icon-only button (e.g., .sidebar-button, .search-button) has both an aria-label and a title, and ensures consistency with the existing .main-menu-toggle pattern.
