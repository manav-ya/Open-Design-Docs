## 2026-04-18 - Sidebar Accessibility Improvements
**Learning:** Icon-only buttons in minified HTML exports often lack descriptive labels, making them inaccessible to screen reader users. Adding explicit `aria-label` attributes directly to the source HTML provides immediate accessibility wins without needing JavaScript hydration.
**Action:** Always scan for icon-only buttons (like sidebars, close buttons, or menu toggles) and ensure they have descriptive `aria-label` attributes.
