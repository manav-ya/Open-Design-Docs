## 2024-05-24 - Accessible names for icon-only buttons
**Learning:** Providing redundant accessible names (e.g., both aria-label and a visually-hidden span with the same text) can lead to repetitive announcements in some screen readers. It is better to use one robust method or ensure they are consistent without being redundant on the same element if not necessary.
**Action:** Use either aria-label OR visually-hidden span for accessible names of icon-only buttons, unless both are required by specific project standards.
