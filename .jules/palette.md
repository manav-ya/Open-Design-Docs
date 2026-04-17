## 2026-04-16 - Improved sidebar accessibility in static export
**Learning:** In static HTML exports like this MDN site, icon-only buttons may lack labels until JavaScript hydration; adding explicit aria-label attributes directly to the HTML ensures immediate accessibility before the application is fully interactive.
**Action:** Always audit static HTML for icon-only buttons and add descriptive aria-labels to ensure accessibility regardless of JavaScript execution state.
