## 2025-02-14 - Icon-only button accessibility in MDN Sidebar

**Learning:** Icon-only buttons (like the sidebar toggle) lack text content, making them inaccessible to screen reader users if `aria-label`, `title`, and `visually-hidden` text are missing.

**Action:** Always add `aria-label`, `title`, and a `visually-hidden` span to icon-only buttons in the sidebar and other layout components.
