## 2026-06-05 - Accessible Labels for Icon-only Buttons
**Learning:** In the MDN export, the `sidebar-button`, `backdrop`, and `article-actions-toggle` are icon-only interactive elements that lack descriptive text. Screen readers only announce them as "button" unless an explicit `aria-label` is provided. Adding these labels significantly improves navigation for users relying on assistive technology.
**Action:** Always verify icon-only buttons in the static HTML and hydration blocks of MDN exports and provide descriptive `aria-label` attributes.
