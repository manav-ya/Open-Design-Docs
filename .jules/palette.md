## 2026-05-30 - Accessibility for icon-only buttons in MDN export
**Learning:** The MDN export contains several icon-only buttons (sidebar-button, backdrop, article-actions-toggle) that lack accessible names, making them difficult for screen reader users to understand.
**Action:** Always ensure `aria-label` and `title` attributes are added to these specific buttons using the standard names: 'Open sidebar', 'Close sidebar', and 'Toggle article actions'.
