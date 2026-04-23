## 2026-04-21 - Improving Baseline Accessibility for Sidebar Interactions
**Learning:** In static HTML exports where JavaScript hydration might be delayed or fail, icon-only functional elements like sidebar toggles and backdrops are completely opaque to screen readers if they lack explicit ARIA labels.
**Action:** Always include descriptive `aria-label` attributes (e.g., "Toggle sidebar", "Close sidebar") directly in the source HTML for all icon-only buttons and modal/sidebar overlays to provide immediate accessibility.
