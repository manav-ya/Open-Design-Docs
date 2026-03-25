# Palette UX Journal

## 2026-03-24 - Accessibility Pattern for Icon-Only Buttons
**Learning:** In MDN's design system, icon-only buttons require a multi-layered accessibility approach: `aria-label` for screen readers, `title` for hover tooltips, and a nested `<span class="visually-hidden">` element to ensure maximum compatibility and avoid regression during reviews.
**Action:** Always include all three elements when patching icon-only buttons in this codebase.
