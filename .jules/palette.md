# Palette Journal - Open Design Docs

This journal records critical UX and accessibility learnings from the Open Design Docs project.

## 2026-06-10 - ARIA Labels for Sidebar Navigation
**Learning:** Icon-only buttons without explicit ARIA labels are inaccessible to screen reader users as they provide no context about their function. Specifically in MDN-style exports, the sidebar toggle and its backdrop overlay are often missed in automated exports but are crucial for navigation.
**Action:** Always provide descriptive `aria-label` attributes for the `sidebar-button` ("Open sidebar") and `backdrop` ("Close sidebar") to ensure full keyboard and screen reader support.
