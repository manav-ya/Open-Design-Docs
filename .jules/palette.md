## 2026-04-05 - Improving sidebar accessibility in MDN exports
**Learning:** Pure icon-only buttons like `sidebar-button` and `backdrop` in the MDN export lack descriptive text, making them inaccessible to screen readers. While some buttons use `visually-hidden` spans, these specific ones are completely empty or only contain icon spans.
**Action:** Always verify icon-only buttons for existing labels or hidden text. Add `aria-label="Toggle sidebar"` for the sidebar trigger and `aria-label="Close sidebar"` for the backdrop/close button to ensure a clear navigation experience.
