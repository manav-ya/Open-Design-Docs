## 2026-06-22 - Icon-only buttons in MDN exports
**Learning:** MDN exports often contain icon-only buttons for responsive UI elements (like sidebars and backdrops) that lack descriptive ARIA labels, making them inaccessible to screen reader users. Additionally, some buttons have redundant `title` and `aria-label` attributes, which can cause double announcements.
**Action:** Always inspect `<button>` elements with `has-icon` or `backdrop` classes in MDN exports for missing `aria-label` attributes and ensure redundant title attributes are removed.
