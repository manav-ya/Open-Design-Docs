# Palette UX Journal

This journal tracks critical UX and accessibility learnings.

## 2026-03-24 - Accessibility for icon-only buttons
**Learning:** In this MDN export, several buttons used for navigation and actions lack descriptive labels, making them inaccessible to screen reader users and confusing for sighted users when hover titles are missing. Even when internal spans exist, adding explicit `aria-label` and `title` attributes ensures consistent behavior across different assistive technologies.
**Action:** Always verify that buttons containing only icons or functional roles (like backdrops) have `aria-label`, `title`, and a `.visually-hidden` span for maximum compatibility.
