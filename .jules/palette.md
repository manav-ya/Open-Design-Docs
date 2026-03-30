# Palette UX Journal

This journal tracks critical UX and accessibility learnings.

## 2025-05-14 - [Accessibility] Improving icon-only buttons
**Learning:** Icon-only buttons often lack descriptive context for screen readers. While some may contain visually hidden text, others are completely empty. Adding both 'aria-label' and 'title' ensures that both screen reader users and mouse users get helpful context.
**Action:** Always check buttons for accessible names. If a button only contains an icon (like a sidebar toggle or close button), add 'aria-label' for screen readers and 'title' for tooltips.
