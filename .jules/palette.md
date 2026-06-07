## 2026-06-07 - Accessible Icon-only Buttons
**Learning:** Icon-only buttons (sidebar toggle, backdrop, ellipses menu) in the MDN export lacked accessible names, making them difficult for screen reader users to navigate. Redundant text in sub-spans is not always a reliable substitute for a clear aria-label on the button itself.
**Action:** Always verify that icon-only buttons have an explicit `aria-label` or `aria-labelledby` attribute.
