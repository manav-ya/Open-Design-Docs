# Palette Journal

## Critical Learnings

### Dual-Attribute Icon Buttons
- **Date:** 2024-03-14
- **Pattern:** Icon-only buttons (like sidebar toggles) should use both `aria-label` and `title` to provide accessibility for screen readers and tooltips for mouse users. However, they should avoid internal `<span>` elements with duplicate text (e.g., `<span class="visually-hidden">`) to prevent double-announcement in some screen reader/browser combinations.
