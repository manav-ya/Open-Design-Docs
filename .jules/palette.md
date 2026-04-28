## 2026-04-26 - [ARIA labels for icon-only buttons]
**Learning:** Icon-only buttons in minified exports often lack descriptive ARIA labels, making them inaccessible to screen reader users. Surgical regex patching is effective for improving accessibility without bloating or corrupting the minified HTML structure.
**Action:** Always check for icon-only buttons in exported/static HTML and ensure they have descriptive `aria-label` attributes.
