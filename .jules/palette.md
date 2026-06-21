## 2026-06-21 - Improving Icon-Only Button Accessibility
**Learning:** Icon-only buttons like the sidebar toggle and backdrop require explicit ARIA labels to be accessible to screen reader users. Additionally, providing both `aria-label` and a redundant `title` with the same text can lead to double-announcements in some screen readers, which degrades the user experience.
**Action:** Always add `aria-label` to icon-only interactive elements and remove redundant `title` attributes when an `aria-label` is present to ensure a clean, accessible interface.
