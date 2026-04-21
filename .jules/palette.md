## 2026-04-20 - Enhancing Accessibility for Icon-Only Navigation
**Learning:** In static HTML exports where JavaScript hydration might be delayed or fail, icon-only buttons like sidebar toggles are completely inaccessible to screen reader users if they lack explicit ARIA labels in the source HTML.
**Action:** Always provide descriptive `aria-label` attributes for icon-only interactive elements directly in the static source to ensure immediate accessibility.
