## 2025-05-14 - [Accessibility fixes for MDN-exported site]
**Learning:** Icon-only buttons in MDN static exports (like `.sidebar-button` and `.backdrop`) often lack accessible names, and redundant labeling (using both `aria-label` and `visually-hidden` text) can cause double announcements in screen readers.
**Action:** Always check for missing ARIA labels on utility buttons and remove redundant screen-reader-only text when an `aria-label` is present. Ensure `aria-controls` and `aria-expanded` are used for interactive UI shell elements.
