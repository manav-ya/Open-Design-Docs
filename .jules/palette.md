## 2026-05-05 - Missing ARIA labels on interactive elements
**Vulnerability:** Sidebar toggle buttons and backdrop overlays without descriptive `aria-label` attributes are inaccessible to screen reader users, who will only hear "button" without context.
**Learning:** For minified or exported UI components where source code is unavailable, surgical patching of HTML attributes is an effective way to improve accessibility without altering the design or layout.
**Prevention:** Ensure all interactive elements that do not have visible text labels are assigned an `aria-label` or `aria-labelledby` attribute during the component design and implementation phase.
