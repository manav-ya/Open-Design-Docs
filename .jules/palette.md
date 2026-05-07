## 2026-05-05 - Missing ARIA labels on icon-only buttons in minified exports
**Learning:** In minified HTML exports where components might be stripped of their original source context, interactive icon-only elements like sidebar toggles and backdrop buttons frequently lose their descriptive labels, rendering them inaccessible to screen readers.
**Action:** Always audit minified HTML for buttons containing only an icon (`<span>` or `<i>`) and ensure they have a descriptive `aria-label`.
