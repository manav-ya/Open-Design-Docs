## 2026-04-18 - Sidebar Accessibility
**Learning:** In static HTML exports like this MDN site, icon-only buttons may lack labels until JavaScript hydration; adding explicit `aria-label` attributes directly to the HTML ensures immediate accessibility before the application is fully interactive.
**Action:** Always add descriptive ARIA labels to icon-only buttons (like 'Toggle sidebar' or 'Close sidebar') in the static HTML to support screen readers from the moment the page loads.
