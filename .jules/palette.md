## 2026-05-13 - [Accessibility of Icon-only Buttons in Static Exports]
**Learning:** In this repository's MDN export, the `sidebar-button` class identifies the sidebar toggle and the `backdrop` class identifies the functional overlay. Both are icon-only and require manual addition of `aria-label` and `title` attributes for accessibility compliance as they lack text nodes.
**Action:** Always check for icon-only buttons and manually inject `aria-label` and `title` attributes when working with static HTML exports.
