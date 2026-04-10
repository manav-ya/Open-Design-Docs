## 2026-04-05 - [Improve sidebar accessibility]
**Learning:** Icon-only buttons without text children require `aria-label` to be accessible to screen reader users. Redundant labels should be avoided when `visually-hidden` text is already present.
**Action:** Add descriptive `aria-label` attributes to pure icon buttons like the sidebar toggle and backdrop.
