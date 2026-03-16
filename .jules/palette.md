## 2026-03-16 - Accessible Icon-Only Buttons in Static Exports
**Learning:** In MDN-style static exports, icon-only buttons like sidebar toggles and backdrops often lack descriptive ARIA labels in the static HTML, even if they are handled by client-side scripts later. Providing these labels in the initial HTML ensures accessibility before and after hydration.
**Action:** Always check icon-only buttons for `aria-label` or `title` attributes in the static source, especially for common UI patterns like sidebars and modals.
