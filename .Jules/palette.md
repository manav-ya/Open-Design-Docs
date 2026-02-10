# Palette's Journal

## 2025-05-14 - Accessibility labels in MDN-style exports
**Learning:** Static HTML exports of MDN content may contain icon-only buttons (like the sidebar toggle) that lack proper accessibility attributes (aria-label, title) and visually hidden text, even if other buttons are correctly labeled.
**Action:** Always audit all interactive elements in static HTML files for accessibility, specifically looking for buttons that only contain an icon span and adding the necessary `aria-label`, `title`, and `.visually-hidden` content.
