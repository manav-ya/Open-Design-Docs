## 2026-06-10 - Improving sidebar control accessibility
**Learning:** Icon-only buttons like the sidebar toggle and the backdrop functional overlay lack accessible names in the MDN export, making them inaccessible to screen reader users who rely on ARIA labels to understand their purpose.
**Action:** Always verify that functional icon-only buttons have descriptive `aria-label` attributes (e.g., 'Open sidebar', 'Close sidebar') to ensure a semantic and inclusive navigation experience.
